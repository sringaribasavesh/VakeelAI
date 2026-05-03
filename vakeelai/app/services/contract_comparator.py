"""
contract_comparator.py
UNIQUE FEATURE 2: Compare two contracts side by side.
No other chatbot does document-vs-document legal comparison.
"""
import os
from app.models.clause import Clause


def compare_contracts(doc1_id: int, doc2_id: int, doc1_name: str, doc2_name: str) -> dict:
    """
    Compare clauses from two documents side by side.
    Returns differences, missing clauses, and risk comparison.
    """
    clauses1 = Clause.query.filter_by(document_id=doc1_id).all()
    clauses2 = Clause.query.filter_by(document_id=doc2_id).all()

    labels1 = {c.label: c for c in clauses1}
    labels2 = {c.label: c for c in clauses2}

    all_labels = set(labels1.keys()) | set(labels2.keys())

    comparison = []
    only_in_doc1 = []
    only_in_doc2 = []
    common = []

    for label in sorted(all_labels):
        in1 = label in labels1
        in2 = label in labels2

        if in1 and in2:
            common.append({
                "label":     label,
                "doc1_text": labels1[label].text[:300],
                "doc2_text": labels2[label].text[:300],
                "doc1_confidence": labels1[label].confidence,
                "doc2_confidence": labels2[label].confidence,
            })
        elif in1:
            only_in_doc1.append(label)
        else:
            only_in_doc2.append(label)

    # AI-powered summary of differences
    summary = _get_comparison_summary(
        doc1_name, doc2_name, common, only_in_doc1, only_in_doc2
    )

    return {
        "doc1_name":    doc1_name,
        "doc2_name":    doc2_name,
        "common":       common,
        "only_in_doc1": only_in_doc1,
        "only_in_doc2": only_in_doc2,
        "total_doc1":   len(clauses1),
        "total_doc2":   len(clauses2),
        "summary":      summary,
    }


def _get_comparison_summary(doc1_name, doc2_name, common, only1, only2) -> str:
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key:
        return (
            f"Comparison complete. {doc1_name} has {len(only1)} unique clauses. "
            f"{doc2_name} has {len(only2)} unique clauses. "
            f"Both share {len(common)} common clause types."
        )
    try:
        import requests
        prompt = f"""Compare these two legal contracts:
Document 1: {doc1_name}
Document 2: {doc2_name}
Common clauses: {[c['label'] for c in common]}
Only in Doc 1: {only1}
Only in Doc 2: {only2}

Give a 3-sentence professional summary of the key differences and which contract 
appears more comprehensive for the signing party."""

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "llama3-8b-8192",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "max_tokens": 300,
            },
            timeout=30,
        )
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Comparison complete. {len(common)} shared clauses found between the two documents."
