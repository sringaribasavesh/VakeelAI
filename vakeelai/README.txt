# VakeelAI — Complete Setup Guide
# AI-Powered Legal Document Intelligence System
# =============================================

## ━━━ STEP 1: INSTALL PYTHON ━━━━━━━━━━━━━━━━━━━━━━

Download Python 3.11 from: https://www.python.org/downloads/
✅ During install, CHECK "Add Python to PATH"
Verify: open CMD and type:
    python --version      → should show Python 3.11.x
    pip --version         → should show pip 24.x


## ━━━ STEP 2: INSTALL OLLAMA (for LLaMA AI model) ━

Download Ollama from: https://ollama.ai/download
Install it (Windows/Mac/Linux installer available)

After install, open a NEW terminal and run:
    ollama pull llama3
    ollama pull nomic-embed-text

This downloads the LLaMA 3 model (~4 GB). Do this while setting up the rest.

To start Ollama (keep this terminal open while using VakeelAI):
    ollama serve


## ━━━ STEP 3: DOWNLOAD THE PROJECT ━━━━━━━━━━━━━━━━

Place the vakeelai/ folder anywhere, e.g.:
    C:\Projects\vakeelai\      (Windows)
    ~/Projects/vakeelai/       (Mac/Linux)

Open a terminal INSIDE the vakeelai/ folder.


## ━━━ STEP 4: CREATE VIRTUAL ENVIRONMENT ━━━━━━━━━━

# Windows:
python -m venv venv
venv\Scripts\activate

# Mac/Linux:
python3 -m venv venv
source venv/bin/activate

You should see (venv) at the start of your terminal prompt.


## ━━━ STEP 5: INSTALL ALL PACKAGES ━━━━━━━━━━━━━━━━

pip install -r requirements.txt

This installs:
  - Flask + extensions (web framework)
  - PyMuPDF (PDF parsing)
  - Transformers + PyTorch (BERT classifier)
  - ChromaDB (vector database)
  - Sentence-Transformers (embeddings)
  - Ollama Python client (LLaMA integration)
  - python-docx (DOCX generation)
  And more...

⚠️  PyTorch is large (~2 GB). This step takes 5–15 minutes.


## ━━━ STEP 6: SET UP ENVIRONMENT FILE ━━━━━━━━━━━━━

Edit the .env file (already created) or create it:

File: vakeelai/.env
Contents:
    SECRET_KEY=your-secret-key-change-this-in-production
    FLASK_ENV=development
    FLASK_DEBUG=1


## ━━━ STEP 7: RUN THE APPLICATION ━━━━━━━━━━━━━━━━━

Make sure you're in the vakeelai/ folder with (venv) active:

    python run.py

You should see:
    * Running on http://0.0.0.0:5000

Open your browser and go to:
    http://localhost:5000/auth/register

Register your first account → it auto-becomes ADMIN.


## ━━━ COMPLETE FEATURE WALKTHROUGH ━━━━━━━━━━━━━━━━

1. REGISTER/LOGIN
   → Go to /auth/register
   → First account = Admin automatically

2. UPLOAD CONTRACT
   → Dashboard → Upload Contract
   → Select PDF or DOCX file
   → System auto-processes: segments clauses → classifies → embeds → risk scores

3. VIEW CLAUSES
   → Documents → View → See all extracted and classified clauses
   → Search/filter clauses by type

4. ASK AI QUESTIONS (RAG)
   → Documents → Ask AI (or /qa/<doc_id>)
   → Type any legal question about the contract
   → AI answers with citations from the actual clauses

5. RISK ANALYSIS
   → Documents → Risk → Full risk report
   → Shows: risk score, missing clauses, dangerous keywords, recommendations

6. GENERATE LEGAL DRAFTS
   → Draft menu → Select document type (NDA, Employment Agreement, etc.)
   → Fill in party names and purpose
   → Download as DOCX

7. ADMIN PANEL
   → Admin menu (admin users only)
   → Manage users, view system stats


## ━━━ FOLDER STRUCTURE ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

vakeelai/
├── run.py                    ← START HERE
├── config.py                 ← All configuration
├── requirements.txt          ← All packages
├── .env                      ← Secret keys
├── app/
│   ├── __init__.py           ← App factory
│   ├── routes/
│   │   ├── auth.py           ← Login/Register/Logout
│   │   ├── dashboard.py      ← Home dashboard
│   │   ├── documents.py      ← Upload/Process/View/Delete
│   │   ├── qa.py             ← AI Q&A (RAG)
│   │   ├── risk.py           ← Risk analysis report
│   │   ├── draft.py          ← Legal draft generation
│   │   └── admin.py          ← Admin panel
│   ├── models/
│   │   ├── user.py           ← User DB model
│   │   ├── document.py       ← Document DB model
│   │   └── clause.py         ← Clause DB model
│   ├── services/
│   │   ├── pdf_parser.py         ← PDF/DOCX text extraction
│   │   ├── clause_segmenter.py   ← Clause splitting
│   │   ├── classifier.py         ← Legal-BERT classification
│   │   ├── embedder.py           ← ChromaDB embedding+retrieval
│   │   ├── rag.py                ← LLaMA question answering
│   │   ├── risk_analyzer.py      ← Risk scoring
│   │   └── draft_generator.py    ← Legal draft generation
│   ├── templates/            ← All HTML pages
│   └── static/css/style.css  ← Full stylesheet
├── data/
│   ├── uploads/              ← Uploaded contracts stored here
│   ├── chroma_db/            ← Vector embeddings stored here
│   └── drafts/               ← Generated DOCX drafts
├── instance/
│   └── vakeelai.db           ← SQLite database (auto-created)
└── ml/classifier/model/      ← Fine-tuned BERT (after training)


## ━━━ COMMON ERRORS & FIXES ━━━━━━━━━━━━━━━━━━━━━━━

❌ "ModuleNotFoundError: No module named 'flask'"
✅ Fix: Make sure (venv) is active. Run: pip install -r requirements.txt

❌ "Error connecting to Ollama"
✅ Fix: Open a separate terminal and run: ollama serve
   The AI Q&A still works with fallback (shows raw clause text)

❌ "torch" installation fails
✅ Fix: pip install torch --index-url https://download.pytorch.org/whl/cpu

❌ "sqlite3" errors
✅ Fix: Delete instance/vakeelai.db and restart. Tables auto-recreate.

❌ Processing fails on PDF upload
✅ Fix: Make sure PyMuPDF installed: pip install pymupdf

❌ Port 5000 already in use
✅ Fix: In run.py, change port=5000 to port=5001


## ━━━ FOR PRESENTATION / DEMO ━━━━━━━━━━━━━━━━━━━━━

Sample test contract PDFs for demo:
  - Download from: https://www.lawdepot.com/contracts/
  - Or use any NDA/employment contract PDF

The system works WITHOUT Ollama (fallback mode):
  - Clause segmentation ✅
  - Classification ✅
  - Risk analysis ✅
  - Q&A shows raw clause text instead of AI answer

For full AI Q&A: Ollama must be running with llama3 pulled.


## ━━━ TECH STACK SUMMARY ━━━━━━━━━━━━━━━━━━━━━━━━━━

Layer          | Technology
---------------|------------------------------------------
Web Framework  | Flask 3.0 + Flask-Login + SQLAlchemy
Database       | SQLite (dev) / PostgreSQL (production)
PDF Parsing    | PyMuPDF (fitz)
NLP Classifier | Zero-shot (cross-encoder/nli-MiniLM2)
Embeddings     | sentence-transformers/all-MiniLM-L6-v2
Vector DB      | ChromaDB (persistent, cosine similarity)
LLM            | LLaMA 3 via Ollama
Draft Output   | python-docx
Frontend       | Jinja2 + Custom CSS + FontAwesome


## ━━━ QUICK START (3 COMMANDS) ━━━━━━━━━━━━━━━━━━━━

cd vakeelai
pip install -r requirements.txt
python run.py

Then open: http://localhost:5000/auth/register
