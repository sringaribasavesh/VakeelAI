"""
rag.py
Retrieval-Augmented Generation for legal Q&A.
Uses Groq API (free, cloud-based LLaMA3) — no local RAM needed.
"""
import os
from app.services.embedder import retrieve_top_k

_SYSTEM_PROMPT = """You are VakeelAI, an expert legal document analysis assistant.

Answer questions ONLY based on the provided contract content.
This includes all sections such as Parties, Definitions, Clauses, and other headings.

- Be precise and cite the section or clause title and page number.
- If the answer is not found, say: "This information is not found in the uploaded contract."
- Do NOT make up information.
- Keep answers concise and professional."""


def answer_legal_query(query: str, document_id: int, top_k: int = 5) -> dict:
    clauses = retrieve_top_k(query, document_id, k=top_k)
    if not clauses:
        return {"answer": "No relevant clauses found in this document.", "citations": [], "context_used": 0}

    context_parts = []
    for i, c in enumerate(clauses, 1):
        context_parts.append(
            f"[Clause {i} | Title: {c['title']} | Label: {c['label']} | Page: {c['page']}]\n{c['text'][:800]}"
        )
    context = "\n\n---\n\n".join(context_parts)
    answer = _call_groq(query, context)
    return {"answer": answer, "citations": clauses, "context_used": len(clauses)}


def _call_groq(query: str, context: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return _rule_based_answer(query, context)
    try:
        import requests
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": _SYSTEM_PROMPT},
                    {"role": "user", "content": f"CONTRACT CLAUSES:\n{context}\n\nQUESTION: {query}"},
                ],
                "temperature": 0.3,
                "max_tokens": 1024,
            },
            timeout=30,
        )
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"[RAG] Groq error: {e}")
        return _rule_based_answer(query, context)


def _rule_based_answer(query: str, context: str) -> str:
    lines = context.split("\n\n---\n\n")
    if lines:
        return f"Based on the contract, here is the most relevant clause:\n\n{lines[0]}\n\n(Add GROQ_API_KEY to .env for full AI answers.)"
    return "Could not generate an answer."
