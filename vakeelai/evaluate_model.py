"""
evaluate_model.py
VakeelAI — Model Accuracy Evaluation & Metrics
Run: python evaluate_model.py
"""
import os, sys, time, json
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def header(t):  print(f"\n{BOLD}{BLUE}{'═'*60}\n  {t}\n{'═'*60}{RESET}")
def ok(t):      print(f"  {GREEN}✅ {t}{RESET}")
def fail(t):    print(f"  {RED}❌ {t}{RESET}")
def warn(t):    print(f"  {YELLOW}⚠️  {t}{RESET}")
def info(t):    print(f"  {CYAN}ℹ️  {t}{RESET}")
def sub(t):     print(f"\n{BOLD}{CYAN}  ── {t} ──{RESET}")

# ── TEST DATA ─────────────────────────────────────────────────────────────────
CLAUSE_TESTS = [
    ("Each party agrees to keep all information received strictly confidential and not disclose to any third party.", "Confidentiality / NDA"),
    ("Either party may terminate this Agreement upon thirty days written notice to the other party.", "Termination"),
    ("Each party shall indemnify and hold harmless the other party from any claims, damages, or liabilities.", "Indemnification"),
    ("Any dispute arising out of this Agreement shall be resolved by binding arbitration.", "Arbitration / Dispute Resolution"),
    ("This Agreement shall be governed by and construed in accordance with the laws of Karnataka, India.", "Governing Law"),
    ("All intellectual property created by the Contractor shall be the sole property of the Client.", "Intellectual Property"),
    ("The Client shall pay the Service Provider a monthly fee of Rs 50,000 within 15 days of invoice.", "Payment / Compensation"),
    ("In no event shall either party be liable for indirect, incidental, or consequential damages.", "Limitation of Liability"),
    ("The Service Provider warrants that all services will be performed in a professional manner.", "Warranty / Representations"),
    ("Neither party may assign this Agreement without prior written consent of the other party.", "Assignment"),
    ("Neither party shall be liable for delays caused by acts of God, natural disasters, or pandemics.", "Force Majeure"),
    ("The employee agrees not to engage in competing business for two years after termination.", "Non-Compete / Non-Solicitation"),
    ("This Agreement shall automatically renew for successive one-year periods unless terminated.", "Renewal / Term"),
    ("All notices shall be in writing and delivered by email or registered post to the addresses specified.", "Notice"),
    ("This Agreement may not be amended except by written instrument signed by both parties.", "Amendment / Modification"),
    ("This Agreement constitutes the entire agreement and supersedes all prior understandings.", "Entire Agreement / Merger"),
    ("If any provision is found unenforceable, remaining provisions shall continue in full force.", "Severability"),
    ("Failure to enforce any provision shall not constitute waiver of that provision.", "Waiver"),
    ("In this Agreement Confidential Information means any non-public information disclosed by either party.", "Definitions / Interpretation"),
    ("The Contractor shall deliver the software module within 30 days as per the project scope.", "Scope of Work / Deliverables"),
    ("All personal data collected shall be processed in accordance with applicable data protection laws.", "Data Protection / Privacy"),
    ("All payments are subject to applicable GST and TDS deductions as per Indian tax laws.", "Taxes / GST / TDS"),
    ("The Service Provider shall maintain professional indemnity insurance throughout the contract term.", "Insurance"),
    ("The Client shall have the right to audit the Service Provider books and records upon notice.", "Audit Rights"),
    ("This Agreement shall be binding upon the successors and permitted assigns of the parties.", "General / Miscellaneous"),
]

# ── TEST 1: CLAUSE CLASSIFICATION ─────────────────────────────────────────────
def test_classification():
    header("TEST 1: CLAUSE CLASSIFICATION ACCURACY (25 Categories)")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        from app.services.classifier import classify_clause
        ok("Classifier loaded successfully")
    except Exception as e:
        fail(f"Cannot load classifier: {e}")
        return {}

    correct = 0
    label_stats = {}
    print(f"\n  {'#':<3} {'Expected':<38} {'Predicted':<38} {'Conf':>5} OK?")
    print(f"  {'-'*95}")

    for i, (text, expected) in enumerate(CLAUSE_TESTS, 1):
        result    = classify_clause(text)
        predicted = result["label"]
        conf      = result["confidence"]
        is_ok     = predicted == expected

        if expected not in label_stats:
            label_stats[expected] = {"c": 0, "t": 0}
        label_stats[expected]["t"] += 1
        if is_ok:
            correct += 1
            label_stats[expected]["c"] += 1

        sym  = f"{GREEN}✅{RESET}" if is_ok else f"{RED}❌{RESET}"
        exp  = expected[:36]
        pred = predicted[:36]
        print(f"  {i:<3} {exp:<38} {pred:<38} {conf:>4.0%} {sym}")

    acc = correct / len(CLAUSE_TESTS) * 100
    sub("Results")
    print(f"  Correct   : {GREEN}{correct}{RESET} / {len(CLAUSE_TESTS)}")
    color = GREEN if acc >= 80 else YELLOW
    print(f"  Accuracy  : {color}{acc:.1f}%{RESET}")

    sub("Per-Label Breakdown")
    for label, s in sorted(label_stats.items()):
        pct = s["c"] / s["t"] * 100
        bar = "█" * int(pct/10) + "░" * (10 - int(pct/10))
        col = GREEN if pct == 100 else (YELLOW if pct >= 50 else RED)
        print(f"  {label:<42} [{bar}] {col}{pct:.0f}%{RESET}")

    return {"accuracy": round(acc, 2), "correct": correct, "total": len(CLAUSE_TESTS)}


# ── TEST 2: EMBEDDING SIMILARITY ──────────────────────────────────────────────
def test_embeddings():
    header("TEST 2: SEMANTIC EMBEDDING QUALITY (RAG)")
    try:
        from app.services.embedder import _get_embedder
        import numpy as np
        model = _get_embedder()
        ok("Embedding model loaded")
    except Exception as e:
        fail(f"Cannot load embedder: {e}")
        return {}

    pairs = [
        ("confidentiality obligations",       "keep information secret",           "HIGH"),
        ("payment terms invoice schedule",    "monthly fee payable within 30 days","HIGH"),
        ("termination of agreement by notice","either party may end the contract", "HIGH"),
        ("confidentiality clause",            "payment of salary",                 "LOW"),
        ("intellectual property ownership",   "food and beverage menu",            "LOW"),
    ]

    correct = 0
    sub("Similarity Tests")
    for t1, t2, expected in pairs:
        e1  = model.encode([t1])[0]
        e2  = model.encode([t2])[0]
        sim = float(np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2)))
        is_ok = (sim > 0.4) if expected == "HIGH" else (sim < 0.6)
        if is_ok:
            correct += 1
            ok(f"[{expected}] '{t1[:28]}' ↔ '{t2[:28]}' = {sim:.3f}")
        else:
            fail(f"[{expected}] '{t1[:28]}' ↔ '{t2[:28]}' = {sim:.3f}")

    acc = correct / len(pairs) * 100
    sub("Results")
    color = GREEN if acc >= 80 else YELLOW
    print(f"  Similarity Accuracy: {color}{acc:.1f}%{RESET}")
    return {"similarity_accuracy": round(acc, 2)}


# ── TEST 3: LEGAL CHAT QUALITY ────────────────────────────────────────────────
def test_legal_chat():
    header("TEST 3: LEGAL CHAT RESPONSE QUALITY")
    try:
        from app.services.legal_chat import chat_with_law
        ok("Legal chat loaded")
    except Exception as e:
        fail(f"Cannot load legal chat: {e}")
        return {}

    tests = [
        ("I was cheated online and lost money",           ["BNS", "IT Act"]),
        ("My employer has not paid my salary for 3 months",["Labour"]),
        ("Explain BNS 2023",                              ["BNS"]),
        ("I received a defective product, no refund",     ["Consumer"]),
        ("Builder not giving possession of my flat",      ["RERA"]),
    ]

    total = 0
    sub("Testing Situations")
    for situation, expected_laws in tests:
        print(f"\n  Query: {situation}")
        result      = chat_with_law(situation)
        answer      = result.get("answer", "")
        laws        = result.get("applicable_laws", [])
        steps       = result.get("next_steps", [])
        portals     = result.get("complaint_portals", [])
        laws_text   = " ".join(laws).lower()
        score       = 0

        if answer and len(answer) > 50 and "Error" not in answer:
            score += 25; ok(f"AI answer: {len(answer)} chars")
        else:
            fail(f"No AI answer: {answer[:60]}")

        hits = sum(1 for l in expected_laws if l.lower() in laws_text)
        if hits == len(expected_laws):
            score += 25; ok(f"Laws detected: {laws}")
        elif hits > 0:
            score += 12; warn(f"Partial laws: {laws}")
        else:
            fail(f"Laws missing. Got: {laws}")

        if len(steps) >= 3:
            score += 25; ok(f"Steps: {len(steps)}")
        else:
            warn(f"Few steps: {len(steps)}")

        if portals:
            score += 25; ok(f"Portals: {[p['name'] for p in portals]}")
        else:
            warn("No portals")

        col = GREEN if score >= 80 else (YELLOW if score >= 50 else RED)
        print(f"  Score: {col}{score}/100{RESET}")
        total += score

    avg = total / len(tests)
    sub("Results")
    col = GREEN if avg >= 80 else YELLOW
    print(f"  Average Score: {col}{avg:.1f}/100{RESET}")
    return {"avg_score": round(avg, 2)}


# ── TEST 4: GROQ API ──────────────────────────────────────────────────────────
def test_groq_api():
    header("TEST 4: GROQ API PERFORMANCE")
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key:
        warn("GROQ_API_KEY not set — skipping")
        return {"status": "skipped"}

    import requests
    prompts = [
        ("Short",  "What is BNS Section 307 in one sentence?",           100),
        ("Medium", "Explain the Indian Contract Act 1872 briefly.",       300),
        ("Long",   "I was cheated online. What action can I take?",       500),
    ]

    results = []
    sub("Response Time Tests")
    for name, prompt, max_tok in prompts:
        start = time.time()
        try:
            r   = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={"model": "llama-3.3-70b-versatile",
                      "messages": [{"role": "user", "content": prompt}],
                      "max_tokens": max_tok, "temperature": 0.3},
                timeout=30)
            elapsed = time.time() - start
            data    = r.json()
            answer  = data["choices"][0]["message"]["content"]
            tokens  = data["usage"]["total_tokens"]
            tps     = data["usage"]["completion_tokens"] / elapsed
            ok(f"{name}: {elapsed:.2f}s | {tokens} tokens | {tps:.0f} tok/s")
            print(f"     → {answer[:80]}...")
            results.append({"name": name, "time": round(elapsed, 2), "tps": round(tps)})
        except Exception as e:
            fail(f"{name}: {e}")
            results.append({"name": name, "error": str(e)})

    good = [r for r in results if "error" not in r]
    if good:
        avg_t = sum(r["time"] for r in good) / len(good)
        avg_s = sum(r["tps"]  for r in good) / len(good)
        sub("Results")
        print(f"  Success: {len(good)}/{len(results)} | Avg time: {avg_t:.2f}s | Avg speed: {avg_s:.0f} tok/s")
    return {"results": results}


# ── TEST 5: SYSTEM CHECK ──────────────────────────────────────────────────────
def test_system():
    header("TEST 5: SYSTEM INTEGRATION CHECK")
    packages = [
        "flask", "flask_sqlalchemy", "flask_login",
        "fitz", "transformers", "chromadb",
        "sentence_transformers", "requests", "docx",
        "dotenv", "pandas", "numpy", "sklearn",
    ]
    sub("Packages")
    all_ok = True
    for pkg in packages:
        try:
            __import__(pkg)
            ok(pkg)
        except ImportError:
            fail(f"{pkg} — NOT INSTALLED")
            all_ok = False

    sub("Service Files")
    files = [
        "app/services/classifier.py",
        "app/services/clause_segmenter.py",
        "app/services/embedder.py",
        "app/services/rag.py",
        "app/services/risk_analyzer.py",
        "app/services/draft_generator.py",
        "app/services/legal_chat.py",
        "app/services/lawyer_finder.py",
    ]
    for f in files:
        path = os.path.join(os.path.dirname(__file__), f)
        if os.path.exists(path):
            ok(f"{f} ({os.path.getsize(path):,} bytes)")
        else:
            fail(f"{f} MISSING")
            all_ok = False

    sub("Environment")
    key = os.environ.get("GROQ_API_KEY", "")
    ok(f"GROQ_API_KEY: {key[:8]}...") if key else warn("GROQ_API_KEY not set")
    return {"ok": all_ok}


# ── FINAL REPORT ──────────────────────────────────────────────────────────────
def final_report(results):
    header("FINAL EVALUATION REPORT — VakeelAI")
    print(f"  Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")

    def grade(s):
        if s >= 90: return f"{GREEN}A+ Excellent{RESET}"
        if s >= 80: return f"{GREEN}A  Very Good{RESET}"
        if s >= 70: return f"{YELLOW}B  Good{RESET}"
        if s >= 60: return f"{YELLOW}C  Average{RESET}"
        return f"{RED}D  Needs Work{RESET}"

    clf  = results.get("clf",  {}).get("accuracy", 0)
    emb  = results.get("emb",  {}).get("similarity_accuracy", 0)
    chat = results.get("chat", {}).get("avg_score", 0)
    api  = results.get("api",  {})
    api_ok = len([r for r in api.get("results",[]) if "error" not in r])
    api_total = max(len(api.get("results",[])), 1)
    api_pct = api_ok / api_total * 100

    print(f"\n  {'Module':<30} {'Score':<15} {'Grade'}")
    print(f"  {'-'*55}")
    print(f"  {'Clause Classification':<30} {clf:.1f}%          {grade(clf)}")
    print(f"  {'Semantic Embeddings':<30} {emb:.1f}%          {grade(emb)}")
    print(f"  {'Legal Chat Quality':<30} {chat:.1f}/100       {grade(chat)}")
    print(f"  {'Groq API':<30} {api_pct:.0f}%           {grade(api_pct)}")

    scores  = [s for s in [clf, emb, chat, api_pct] if s > 0]
    overall = sum(scores) / len(scores) if scores else 0
    print(f"\n  {BOLD}{'OVERALL':<30} {overall:.1f}%          {grade(overall)}{RESET}")
    print(f"\n  Key Stats:")
    print(f"  • Clause Categories : 25")
    print(f"  • Indian Laws       : 25+")
    print(f"  • BNS 2023 Sections : 70+")
    print(f"  • Complaint Portals : 15")
    print(f"  • LLM Model         : LLaMA 3.3 70B (Groq)")
    print(f"\n{BOLD}{BLUE}{'═'*60}{RESET}\n")

    with open("evaluation_report.json", "w") as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "overall": round(overall, 2),
            "classification_accuracy": clf,
            "embedding_accuracy": emb,
            "chat_score": chat,
            "api_success_rate": api_pct,
        }, f, indent=2)
    ok("Report saved to evaluation_report.json")


# ── MAIN ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n{BOLD}{CYAN}  VakeelAI Model Evaluation Suite — MSRUAS CSE{RESET}\n")
    results = {}
    results["sys"]  = test_system()
    results["clf"]  = test_classification()
    results["emb"]  = test_embeddings()
    results["chat"] = test_legal_chat()
    results["api"]  = test_groq_api()
    final_report(results)