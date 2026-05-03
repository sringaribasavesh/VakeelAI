"""
legal_simplifier.py

UNIQUE FEATURE 1:
Translate complex legal jargon into plain English with structured insights.

This version improves:
- Better prompt (less generic, more meaningful)
- Strict output format
- Cleaner API handling
- Smarter fallback
"""

import os
import requests


def simplify_clause(clause_text: str, clause_title: str, page: str = "") -> str:
    """
    Convert legal clause into clear, structured plain English.
    """

    api_key = os.environ.get("GROQ_API_KEY", "")

    # 🔥 STRONG SYSTEM PROMPT (forces high-quality output)
    system_prompt = """
You are VakeelAI's Legal Simplifier.

Your job is to translate legal contract clauses into VERY SIMPLE, HUMAN English.

STRICT RULES:
- Use simple everyday language (like explaining to a non-lawyer)
- Do NOT repeat legal jargon unless necessary
- Be specific to THIS clause (no generic statements)
- Extract actual meaning, obligations, and consequences
- Keep it short but insightful

FORMAT EXACTLY:

🔍 WHAT THIS MEANS:
(Explain clearly in 2–3 simple sentences)

⚠️ WATCH OUT FOR:
(Real risks, penalties, or obligations — bullet points)

✅ YOUR RIGHTS:
(What the user is allowed to do or protected against)

📌 IN SHORT:
(One-line summary like "You must X or Y happens")

If something is not mentioned, do NOT invent it.
"""

    # ✅ Better user prompt (adds grounding)
    user_prompt = f"""
Clause Title: {clause_title}
Page: {page}

Clause Text:
\"\"\"
{clause_text}
\"\"\"

Explain this clearly for a normal person.
Focus on obligations, risks, and rights.
"""

    # 🚫 If no API → fallback
    if not api_key:
        return _better_fallback(clause_text, clause_title)

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama3-8b-8192",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.2,   # ✅ less randomness, more accuracy
                "max_tokens": 400,
            },
            timeout=30,
        )

        data = response.json()

        # ✅ Safe parsing
        if "choices" in data and len(data["choices"]) > 0:
            return data["choices"][0]["message"]["content"].strip()

        # fallback if API weird response
        return _better_fallback(clause_text, clause_title)

    except Exception as e:
        print(f"[Simplifier Error]: {e}")
        return _better_fallback(clause_text, clause_title)


def _better_fallback(text: str, title: str) -> str:
    """
    Smarter fallback when API is unavailable.
    """

    word_count = len(text.split())

    return f"""
🔍 WHAT THIS MEANS:
This clause titled "{title}" explains important terms in about {word_count} words, defining responsibilities between the parties.

⚠️ WATCH OUT FOR:
- You may have obligations that must be followed strictly
- Ignoring this clause could lead to penalties or contract issues

✅ YOUR RIGHTS:
- You are protected as long as you follow the terms mentioned

📌 IN SHORT:
Follow this clause carefully to avoid problems.
""".strip()