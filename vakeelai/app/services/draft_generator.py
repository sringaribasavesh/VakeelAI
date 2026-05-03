"""
draft_generator.py
Generates legal drafts using Groq API (free, cloud LLaMA3).
No local RAM needed.
"""
import os
from datetime import date

DRAFT_TYPES = {
    "nda":          "Non-Disclosure Agreement (NDA)",
    "employment":   "Employment Agreement",
    "service":      "Service Agreement",
    "partnership":  "Partnership Agreement",
    "loan":         "Loan Agreement",
    "lease":        "Lease Agreement",
    "consultancy":  "Consultancy Agreement",
    "termination":  "Termination Notice",
    "cease_desist": "Cease and Desist Letter",
}


_SYSTEM_PROMPT = """You are VakeelAI, an expert Indian legal document drafter.
Generate a complete, professional, and legally structured document following INDIAN legal format.

INDIAN FORMAT RULES:
- Use Indian Rupees (₹) NOT dollars ($)
- Reference Indian laws: Indian Contract Act 1872, Arbitration & Conciliation Act 1996
- Governing law must be Laws of India
- Use Indian date format: DD/MM/YYYY
- Jurisdiction must be specific Indian city court
- Use BNS 2023 for criminal matters (not IPC)
- Stamp duty clause must mention Indian Stamp Act 1899
- Currency in Indian Rupees with words (e.g. ₹1,00,000 — Rupees One Lakh Only)
- Dispute resolution under Arbitration & Conciliation Act 1996 (India)
- Signature block must include 2 witnesses (Indian legal requirement)
Do NOT add placeholders — use the exact values provided."""


def generate_draft(draft_type: str, party_a: str, party_b: str, purpose: str, extra_info: str = "") -> dict:
    title = DRAFT_TYPES.get(draft_type, "Legal Agreement")
    today = date.today().strftime("%d/%m/%Y")
    prompt = _build_prompt(draft_type, title, party_a, party_b, purpose, today, extra_info)
    content = _call_groq(prompt)
    return {"title": title, "content": content, "type": draft_type}


def _build_prompt(draft_type, title, party_a, party_b, purpose, today, extra_info):
    return f"""Draft a complete {title} with the following details:

Date: {today}
Party A (First Party): {party_a}
Party B (Second Party): {party_b}
Purpose / Description: {purpose}
Additional Details: {extra_info if extra_info else "None"}

The document must include:
1. Title and Date
2. Parties Section
3. Recitals / Background
4. Definitions
5. Core Obligations of each party
6. Confidentiality clause
7. Term and Termination
8. Governing Law and Jurisdiction
9. Dispute Resolution / Arbitration
10. Limitation of Liability
11. Entire Agreement clause
12. Signature block for both parties

Generate the complete document now:"""


def _call_groq(prompt: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return _template_fallback(prompt)
    try:
        import requests
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": _SYSTEM_PROMPT},
                    {"role": "user",   "content": prompt},
                ],
                "temperature": 0.3,
                "max_tokens": 2048,
            },
            timeout=60,
        )
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"[DraftGen] Groq error: {e}")
        return _template_fallback(prompt)


def _template_fallback(prompt: str) -> str:
    return f"""GROQ_API_KEY not set in .env file.

To enable AI draft generation:
1. Go to https://console.groq.com
2. Sign up free
3. Create API key
4. Add to your .env file:
   GROQ_API_KEY=your_key_here
5. Restart: python run.py

Your prompt was:
{prompt}"""


def save_draft_as_docx(content: str, title: str, output_dir: str) -> str:
    from docx import Document
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    import os

    doc = Document()
    heading = doc.add_heading(title, level=0)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for line in content.split("\n"):
        line = line.strip()
        if not line:
            doc.add_paragraph("")
            continue
        if (line[0].isdigit() and "." in line[:3]) or (line.isupper() and len(line) < 60):
            doc.add_heading(line, level=2)
        else:
            para = doc.add_paragraph(line)
            para.style.font.size = Pt(11)

    os.makedirs(output_dir, exist_ok=True)
    safe_title = title.replace(" ", "_").replace("/", "-")[:50]
    file_path = os.path.join(output_dir, f"{safe_title}_{date.today()}.docx")
    doc.save(file_path)
    return file_path
