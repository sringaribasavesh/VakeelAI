"""
classifier.py - Enhanced with 25 clause categories using zero-shot classification
"""
import os

CLAUSE_LABELS = [
    "Confidentiality / NDA",
    "Termination",
    "Indemnification",
    "Arbitration / Dispute Resolution",
    "Governing Law",
    "Intellectual Property",
    "Payment / Compensation",
    "Limitation of Liability",
    "Warranty / Representations",
    "Assignment",
    "Force Majeure",
    "Non-Compete / Non-Solicitation",
    "Renewal / Term",
    "Notice",
    "Amendment / Modification",
    "Entire Agreement / Merger",
    "Severability",
    "Waiver",
    "Definitions / Interpretation",
    "Scope of Work / Deliverables",
    "Data Protection / Privacy",
    "Taxes / GST / TDS",
    "Insurance",
    "Audit Rights",
    "General / Miscellaneous",
]

_pipeline = None


def _load_pipeline():
    global _pipeline
    if _pipeline is not None:
        return _pipeline
    from transformers import pipeline as hf_pipeline
    print("[Classifier] Loading zero-shot classifier …")
    _pipeline = hf_pipeline(
        "zero-shot-classification",
        model="cross-encoder/nli-MiniLM2-L6-H768",
    )
    return _pipeline


def classify_clause(text: str) -> dict:
    """Classify a clause text into one of 25 legal categories."""
    # Rule-based pre-classification (fast, no model needed)
    rule = _rule_based_classify(text.lower())
    if rule:
        return rule

    try:
        clf    = _load_pipeline()
        result = clf(text[:1000], candidate_labels=CLAUSE_LABELS, multi_label=False)
        return {"label": result["labels"][0], "confidence": round(result["scores"][0], 4)}
    except Exception as e:
        print(f"[Classifier] Error: {e}")
        return _rule_based_classify(text.lower()) or {"label": "General / Miscellaneous", "confidence": 0.5}


def _rule_based_classify(text: str) -> dict | None:
    """Fast keyword-based classification before using ML model."""
    rules = [
        (["confidential", "non-disclosure", "nda", "proprietary information", "trade secret"], "Confidentiality / NDA", 0.92),
        (["terminat", "expir", "end of agreement", "cessation", "wind up"], "Termination", 0.91),
        (["indemnif", "hold harmless", "defend and indemnify"], "Indemnification", 0.90),
        (["arbitrat", "dispute resolution", "mediat", "conciliat", "adr"], "Arbitration / Dispute Resolution", 0.91),
        (["governing law", "applicable law", "jurisdiction", "courts of"], "Governing Law", 0.95),
        (["intellectual property", "ip ", "patent", "copyright", "trademark", "invention", "work product"], "Intellectual Property", 0.92),
        (["payment", "invoice", "fee", "remunerat", "salary", "wages", "compensation", "price"], "Payment / Compensation", 0.91),
        (["limitation of liability", "cap on liability", "in no event shall", "aggregate liability"], "Limitation of Liability", 0.93),
        (["warrant", "represent", "guarantees that", "as-is"], "Warranty / Representations", 0.89),
        (["assign", "transfer of rights", "novation", "delegate"], "Assignment", 0.90),
        (["force majeure", "act of god", "beyond reasonable control", "pandemic", "natural disaster"], "Force Majeure", 0.93),
        (["non-compete", "non compete", "non-solicit", "not solicit", "not compete"], "Non-Compete / Non-Solicitation", 0.91),
        (["renewal", "auto-renew", "successive term", "extension of term"], "Renewal / Term", 0.90),
        (["notice", "notification", "written notice", "notify"], "Notice", 0.88),
        (["amendment", "modification", "modify this agreement", "variation"], "Amendment / Modification", 0.89),
        (["entire agreement", "whole agreement", "supersedes all prior"], "Entire Agreement / Merger", 0.93),
        (["severab", "if any provision", "invalid provision", "unenforceable"], "Severability", 0.92),
        (["waiver", "failure to enforce", "no waiver"], "Waiver", 0.91),
        (["definitions", "means ", "shall mean", "defined as", "interpretation"], "Definitions / Interpretation", 0.89),
        (["scope of work", "deliverable", "services to be provided", "project scope"], "Scope of Work / Deliverables", 0.90),
        (["personal data", "data protection", "gdpr", "dpdp", "data subject", "data processor", "privacy policy"], "Data Protection / Privacy", 0.92),
        (["tax", "gst", "tds", "withholding tax", "indirect tax", "service tax"], "Taxes / GST / TDS", 0.91),
        (["insurance", "indemnity insurance", "professional indemnity", "public liability"], "Insurance", 0.92),
        (["audit", "inspection right", "right to audit", "books and records"], "Audit Rights", 0.91),
    ]
    for keywords, label, confidence in rules:
        if any(kw in text for kw in keywords):
            return {"label": label, "confidence": confidence}
    return None


def classify_clauses_batch(clause_texts: list) -> list:
    return [classify_clause(t) for t in clause_texts]
