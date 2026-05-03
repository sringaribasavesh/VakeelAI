"""
embedder.py
Generates embeddings for clauses and stores/retrieves them from ChromaDB.
Uses sentence-transformers (no Ollama required for embedding).
"""
import uuid
from flask import current_app

_chroma_client = None
_collection    = None
_embedder      = None


def _get_embedder():
    global _embedder
    if _embedder is None:
        from sentence_transformers import SentenceTransformer
        print("[Embedder] Loading sentence-transformer model …")
        _embedder = SentenceTransformer("all-MiniLM-L6-v2")  # 80 MB, fast
    return _embedder


def _get_collection():
    global _chroma_client, _collection
    if _collection is None:
        import chromadb
        chroma_path = current_app.config["CHROMA_PATH"]
        _chroma_client = chromadb.PersistentClient(path=chroma_path)
        _collection    = _chroma_client.get_or_create_collection(
            name="vakeelai_clauses",
            metadata={"hnsw:space": "cosine"},
        )
    return _collection


def embed_and_store(clause_dicts: list[dict], document_id: int) -> list[str]:
    """
    Embed and store clauses/sections in ChromaDB.
    Now includes title + label + text for better retrieval.
    """
    model      = _get_embedder()
    collection = _get_collection()

    # ✅ Include title + label + text (CRITICAL FIX)
    texts = [
        f"{c.get('title','')} {c.get('label','')} {c['text']}"
        for c in clause_dicts
    ]

    embeddings = model.encode(texts, show_progress_bar=False).tolist()

    chroma_ids = []
    for clause, emb, full_text in zip(clause_dicts, embeddings, texts):
        cid = f"doc{document_id}_clause{clause['index']}_{uuid.uuid4().hex[:6]}"

        collection.add(
            ids=[cid],
            embeddings=[emb],

            # ✅ Store enriched text instead of raw text
            documents=[full_text],

            metadatas=[{
                "document_id":  str(document_id),
                "clause_index": str(clause["index"]),
                "title":        clause.get("title", ""),
                "label":        clause.get("label", ""),
                "page":         str(clause.get("page", 1)),

                # ✅ Mark important sections
                "is_section": str(
                    clause.get("title","").lower() in ["parties", "definitions"]
                )
            }],
        )

        chroma_ids.append(cid)

    return chroma_ids

def retrieve_top_k(query: str, document_id: int, k: int = 10) -> list[dict]:
    """
    Improved semantic retrieval with query expansion + better recall.
    """
    model      = _get_embedder()
    collection = _get_collection()

    # ✅ Query Expansion (IMPORTANT FIX)
    expanded_query = f"""
    {query}
    parties section contracting parties disclosing party receiving party
    agreement participants company names
    """

    q_emb = model.encode([expanded_query]).tolist()

    results = collection.query(
        query_embeddings=q_emb,
        n_results=k,  # ✅ Increased from 5 → 10
        where={"document_id": str(document_id)},
        include=["documents", "metadatas", "distances"],
    )

    clauses = []
    if results and results["documents"]:
        for text, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            clauses.append({
                "text":         text,
                "title":        meta.get("title", ""),
                "label":        meta.get("label", ""),
                "page":         meta.get("page", "?"),
                "clause_index": meta.get("clause_index", "?"),
                "similarity":   round(1 - dist, 4),

                # ✅ Section flag
                "is_section":   meta.get("is_section", "False"),
            })

    # ✅ Optional: boost important sections like PARTIES
    clauses = sorted(
        clauses,
        key=lambda x: (
            x["is_section"] == "True",  # prioritize sections
            x["similarity"]
        ),
        reverse=True
    )

    # ✅ Debug (optional)
    print("\n🔍 Retrieved Results:")
    for c in clauses:
        print(f"{c['title']} | score={c['similarity']}")

    return clauses


def delete_document_embeddings(document_id: int):
    """Remove all ChromaDB entries for a document."""
    collection = _get_collection()
    results = collection.get(where={"document_id": str(document_id)})
    if results and results["ids"]:
        collection.delete(ids=results["ids"])
