"""
legal_news.py
Indian Law Compliance Checker - Comprehensive version.
Checks ALL uploaded contracts against Indian laws automatically.
"""
import os

INDIAN_LAWS = {
    "Indian Contract Act 1872": {
        "keywords": ["agreement", "contract", "offer", "acceptance", "consideration",
                     "party", "parties", "obligations", "terms", "conditions"],
        "requirements": {
            "Free consent of all parties (Section 14)": ["consent", "agree", "willingly", "voluntary"],
            "Lawful consideration stated (Section 23)": ["consideration", "payment", "fee", "compensation", "value"],
            "Lawful object / purpose (Section 23)": ["purpose", "object", "scope", "services", "work"],
            "Parties are competent to contract (Section 11)": ["party", "parties", "company", "individual", "person"],
            "Agreement not declared void (Section 24-30)": ["void", "voidable", "illegal", "unlawful"],
        },
        "about": "Governs all contracts in India. Every agreement must satisfy Section 10.",
    },
    "Indian Stamp Act 1899": {
        "keywords": ["agreement", "contract", "deed", "lease", "loan", "mortgage",
                     "transfer", "sale", "execute", "sign"],
        "requirements": {
            "Adequate stamp duty mentioned": ["stamp", "duty", "stamped", "notarized"],
            "Registration requirement addressed": ["register", "registration", "notarize", "attest"],
        },
        "about": "Requires payment of stamp duty on legal documents. Non-stamped documents are inadmissible.",
    },
    "Arbitration & Conciliation Act 1996": {
        "keywords": ["arbitration", "dispute", "resolution", "mediation", "conciliation",
                     "arbitrator", "tribunal", "adjudication"],
        "requirements": {
            "Arbitration clause is in writing (Section 7)": ["arbitration", "written", "writing"],
            "Seat/place of arbitration specified": ["seat", "place", "venue", "bengaluru", "delhi", "mumbai", "india"],
            "Number of arbitrators specified (must be odd)": ["arbitrator", "sole", "three", "panel"],
            "Governing arbitration rules mentioned": ["rules", "act", "icc", "ica", "uncitral", "1996"],
        },
        "about": "Governs arbitration proceedings in India. Arbitration clause must comply with this Act.",
    },
    "IT Act 2000 & Amendment 2008": {
        "keywords": ["data", "digital", "electronic", "cyber", "online", "software",
                     "internet", "email", "website", "cloud", "information technology"],
        "requirements": {
            "Electronic signature validity addressed": ["electronic", "digital signature", "e-sign", "esign"],
            "Data security obligations stated": ["security", "secure", "protect", "encryption", "confidential"],
            "Cybersecurity compliance mentioned": ["cyber", "breach", "hack", "unauthorized access"],
            "Electronic record keeping addressed": ["record", "electronic", "digital", "stored", "backup"],
        },
        "about": "Governs electronic transactions and cybersecurity in India.",
    },
    "DPDP Act 2023 (Digital Personal Data Protection)": {
        "keywords": ["personal data", "privacy", "data subject", "data processor", "data fiduciary",
                     "consent", "personal information", "user data", "customer data"],
        "requirements": {
            "Explicit consent for data processing": ["consent", "explicit", "permission", "authorize"],
            "Purpose limitation stated": ["purpose", "limited", "specific", "only for"],
            "Data retention period specified": ["retention", "period", "duration", "delete", "erase", "destroy"],
            "Data breach notification obligation": ["breach", "notify", "notification", "incident", "72 hours"],
            "Data principal rights addressed": ["rights", "access", "correction", "erasure", "portability"],
        },
        "about": "India's landmark data protection law. Applies to any processing of digital personal data.",
    },
    "Payment of Wages Act 1936": {
        "keywords": ["salary", "wages", "payment", "compensation", "remuneration",
                     "employee", "employer", "payroll", "bonus", "incentive"],
        "requirements": {
            "Payment timeline specified (within 7/10 days)": ["days", "payment", "within", "salary", "wages"],
            "Mode of payment mentioned": ["bank", "transfer", "cheque", "online", "neft", "rtgs"],
            "Deductions clearly listed": ["deduction", "pf", "esi", "tds", "tax", "insurance"],
        },
        "about": "Regulates payment of wages to employees in India.",
    },
    "Indian Partnership Act 1932": {
        "keywords": ["partner", "partnership", "firm", "joint venture", "profit sharing",
                     "loss sharing", "managing partner", "sleeping partner"],
        "requirements": {
            "Partners and their roles defined": ["partner", "managing", "active", "sleeping", "role"],
            "Profit/loss sharing ratio stated": ["profit", "loss", "sharing", "ratio", "percentage", "%"],
            "Duration of partnership mentioned": ["duration", "term", "period", "years", "dissolve"],
            "Capital contribution specified": ["capital", "contribution", "invest", "amount", "fund"],
        },
        "about": "Governs partnership firms in India.",
    },
    "Specific Relief Act 1963": {
        "keywords": ["specific performance", "injunction", "relief", "remedy",
                     "breach", "damages", "enforce", "court order"],
        "requirements": {
            "Remedies for breach specified": ["remedy", "damages", "compensation", "breach", "default"],
            "Specific performance clause present": ["specific performance", "enforce", "compel"],
            "Injunction provisions addressed": ["injunction", "restrain", "prevent", "stop"],
        },
        "about": "Provides specific remedies for breach of contract in Indian courts.",
    },
    "Employees' Provident Fund Act 1952": {
        "keywords": ["pf", "provident fund", "epf", "employee", "employer",
                     "retirement", "gratuity", "esi", "employee benefits"],
        "requirements": {
            "PF contribution mentioned": ["pf", "provident fund", "epf", "12%", "contribution"],
            "ESI contribution addressed": ["esi", "esic", "insurance", "health"],
            "Gratuity provisions included": ["gratuity", "five years", "15 days", "service"],
        },
        "about": "Mandatory for organizations with 20+ employees. PF @ 12% of basic salary.",
    },
    "Consumer Protection Act 2019": {
        "keywords": ["consumer", "customer", "goods", "services", "product",
                     "warranty", "defect", "complaint", "refund", "return"],
        "requirements": {
            "Consumer rights and remedies stated": ["consumer", "rights", "complaint", "redressal"],
            "Warranty/guarantee terms defined": ["warranty", "guarantee", "defect", "repair", "replace"],
            "Refund policy mentioned": ["refund", "return", "cancellation", "money back"],
            "Grievance redressal mechanism": ["grievance", "complaint", "forum", "redressal", "dispute"],
        },
        "about": "Protects consumer rights in India. Applies to all goods and services transactions.",
    },
}

ESSENTIAL_CLAUSES_FOR_ALL = [
    "Parties clearly identified",
    "Consideration / Payment terms",
    "Duration / Term of agreement",
    "Termination conditions",
    "Governing law (Indian law)",
    "Dispute resolution mechanism",
    "Confidentiality obligations",
    "Signatures of all parties",
]


def check_compliance(clauses: list) -> dict:
    """
    Comprehensive Indian law compliance check.
    Automatically detects applicable laws and checks requirements.
    """
    full_text = " ".join(
        (c.text if hasattr(c, "text") else c.get("text", "")).lower()
        for c in clauses
    )
    titles_text = " ".join(
        (c.title if hasattr(c, "title") else c.get("title", "")).lower()
        for c in clauses
    )
    combined = full_text + " " + titles_text

    applicable_laws    = []
    compliant_items    = []
    compliance_gaps    = []
    law_details        = []

    for law_name, law_info in INDIAN_LAWS.items():
        keyword_hits = [kw for kw in law_info["keywords"] if kw in combined]
        if not keyword_hits:
            continue

        applicable_laws.append(law_name)
        law_compliant = []
        law_gaps      = []

        for requirement, check_words in law_info["requirements"].items():
            found = any(word in combined for word in check_words if len(word) > 3)
            if found:
                compliant_items.append({"law": law_name, "requirement": requirement})
                law_compliant.append(requirement)
            else:
                compliance_gaps.append({
                    "law":         law_name,
                    "requirement": requirement,
                    "tip":         law_info["about"],
                })
                law_gaps.append(requirement)

        law_details.append({
            "name":      law_name,
            "about":     law_info["about"],
            "compliant": law_compliant,
            "gaps":      law_gaps,
            "score":     round(len(law_compliant) / max(len(law_info["requirements"]), 1) * 100),
        })

    # Check essential clauses present in any Indian contract
    essential_present = []
    essential_missing = []
    clause_labels = [
        (c.label if hasattr(c, "label") else c.get("label", "")).lower()
        for c in clauses
    ]

    essential_map = {
        "Parties clearly identified":       ["party", "parties", "general"],
        "Consideration / Payment terms":    ["payment", "compensation"],
        "Duration / Term of agreement":     ["renewal", "term"],
        "Termination conditions":           ["termination"],
        "Governing law (Indian law)":       ["governing law"],
        "Dispute resolution mechanism":     ["arbitration", "dispute"],
        "Confidentiality obligations":      ["confidentiality", "nda"],
        "Signatures of all parties":        ["general", "miscellaneous"],
    }

    for essential, label_keywords in essential_map.items():
        found = any(
            any(kw in label for kw in label_keywords)
            for label in clause_labels
        )
        if found:
            essential_present.append(essential)
        else:
            essential_missing.append(essential)

    total_checks = len(compliant_items) + len(compliance_gaps)
    compliance_score = round(len(compliant_items) / max(total_checks, 1) * 100)

    # Get AI legal advice
    ai_advice = _get_ai_legal_advice(applicable_laws, compliance_gaps, full_text[:500])

    return {
        "applicable_laws":   applicable_laws,
        "compliant_items":   compliant_items,
        "compliance_gaps":   compliance_gaps,
        "law_details":       law_details,
        "essential_present": essential_present,
        "essential_missing": essential_missing,
        "compliance_score":  compliance_score,
        "total_checked":     total_checks,
        "ai_advice":         ai_advice,
    }


def _get_ai_legal_advice(laws: list, gaps: list, context: str) -> str:
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key or not gaps:
        if not gaps:
            return "✅ This contract appears to be well-structured and compliant with applicable Indian laws. Standard legal review is still advised before signing."
        return "⚠️ Several compliance gaps detected. Consult a qualified Indian lawyer before executing this contract."

    try:
        import requests
        gap_text = "\n".join(f"- {g['law']}: {g['requirement']}" for g in gaps[:5])
        prompt = f"""As an Indian legal expert, review these compliance gaps in a contract:

Applicable Laws: {', '.join(laws[:4])}
Compliance Gaps Found:
{gap_text}

Give 3-4 specific, actionable recommendations to fix these gaps under Indian law.
Keep it practical and professional. Max 150 words."""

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
        return "Consult a qualified Indian lawyer to address the compliance gaps identified above."
