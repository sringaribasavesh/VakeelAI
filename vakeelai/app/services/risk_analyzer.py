"""
risk_analyzer.py (IMPROVED)

Enhancements:
- Fuzzy clause detection
- Keyword severity weighting
- Clause-level risk scoring
- Context snippets for explainability
"""

from flask import current_app
import re

# ✅ Essential clauses with variations
ESSENTIAL_CLAUSES = {
    "termination": ["termination", "term and termination", "end of agreement"],
    "confidentiality": ["confidentiality", "nda", "non-disclosure"],
    "indemnification": ["indemnification", "indemnity"],
    "governing law": ["governing law", "jurisdiction"],
    "liability": ["limitation of liability", "liability"],
    "payment": ["payment", "compensation", "fees"],
    "dispute": ["dispute resolution", "arbitration"],
}

# ✅ Keyword severity
HIGH_RISK_KEYWORDS = {
    "unlimited liability": ("High", "Exposes party to unlimited financial risk."),
    "irrevocable": ("Medium", "Cannot be changed later."),
    "perpetual": ("High", "No end date for obligation."),
    "without limitation": ("High", "Removes restrictions on liability."),
    "sole discretion": ("Medium", "One party has full control."),
    "indemnify and hold harmless": ("High", "Broad legal responsibility."),
    "non-refundable": ("Medium", "Money cannot be recovered."),
    "automatic renewal": ("Medium", "Renews without explicit consent."),
    "waive all claims": ("High", "Gives up legal rights."),
    "unilateral": ("High", "One-sided decision power."),
}

def _fuzzy_match(label: str, patterns: list[str]) -> bool:
    label = label.lower()
    return any(p in label for p in patterns)


def analyze_risk(clauses: list) -> dict:

    w_missing  = current_app.config.get("RISK_WEIGHT_MISSING", 0.5)
    w_keywords = current_app.config.get("RISK_WEIGHT_KEYWORDS", 0.5)

    all_text = ""
    clause_risks = []

    # ── Collect text
    for c in clauses:
        text = c.text if hasattr(c, "text") else c.get("text", "")
        all_text += " " + text.lower()

    # ── Missing clauses (fuzzy)
    present = set()

    for c in clauses:
        label = c.label if hasattr(c, "label") else c.get("label", "")
        for key, patterns in ESSENTIAL_CLAUSES.items():
            if _fuzzy_match(label, patterns):
                present.add(key)

    missing = [k for k in ESSENTIAL_CLAUSES if k not in present]
    missing_ratio = len(missing) / len(ESSENTIAL_CLAUSES)

    # ── Keyword detection + clause-level risk
    flagged = []
    total_keyword_score = 0

    for c in clauses:
        text = (c.text if hasattr(c, "text") else c.get("text", "")).lower()
        title = c.title if hasattr(c, "title") else c.get("title", "Unknown")

        clause_score = 0
        clause_flags = []

        for kw, (severity, reason) in HIGH_RISK_KEYWORDS.items():
            if kw in text:
                score = {"Low": 1, "Medium": 2, "High": 3}[severity]
                clause_score += score
                total_keyword_score += score

                # 🔥 Extract snippet
                match = re.search(rf".{{0,40}}{kw}.{{0,40}}", text)
                snippet = match.group(0) if match else kw

                clause_flags.append({
                    "keyword": kw,
                    "severity": severity,
                    "reason": reason,
                    "snippet": snippet,
                })

                flagged.append({
                    "keyword": kw,
                    "severity": severity,
                    "reason": reason,
                    "found_in_clause": title,
                })

        clause_risks.append({
            "clause": title,
            "risk_score": clause_score,
            "flags": clause_flags,
        })

    keyword_ratio = min(total_keyword_score / 50, 1.0)

    # ── Final risk score
    risk_score = round((w_missing * missing_ratio + w_keywords * keyword_ratio) * 100, 1)

    if risk_score < 30:
        risk_level = "Low"
    elif risk_score < 60:
        risk_level = "Medium"
    else:
        risk_level = "High"

    # ── Recommendations (smarter)
    recommendations = []

    if missing:
        recommendations.append(
            f"Missing important clauses: {', '.join(missing)}."
        )

    high_flags = [f for f in flagged if f["severity"] == "High"]

    if high_flags:
        recommendations.append(
            f"{len(high_flags)} high-risk terms detected. Review carefully."
        )

    if risk_score > 60:
        recommendations.append("Strongly recommended: consult a lawyer.")

    if not recommendations:
        recommendations.append("No major risks detected. Standard review advised.")

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "missing_clauses": missing,
        "flagged_keywords": flagged,
        "clause_risks": clause_risks,  # 🔥 NEW
        "recommendations": recommendations,
    }
    