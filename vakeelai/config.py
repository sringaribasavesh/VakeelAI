import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # ── Security ──────────────────────────────────────────
    SECRET_KEY = os.environ.get("SECRET_KEY", "vakeelai-super-secret-key-2024")

    # ── Database ──────────────────────────────────────────
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "instance", "vakeelai.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ── File Uploads ──────────────────────────────────────
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "data", "uploads")
    ALLOWED_EXTENSIONS = {"pdf", "docx", "doc"}
    MAX_CONTENT_LENGTH = 32 * 1024 * 1024   # 32 MB

    # ── ChromaDB ──────────────────────────────────────────
    CHROMA_PATH = os.path.join(BASE_DIR, "data", "chroma_db")

    # ── Drafts output ─────────────────────────────────────
    DRAFTS_FOLDER = os.path.join(BASE_DIR, "data", "drafts")

    # ── ML / Classifier ───────────────────────────────────
    CLASSIFIER_MODEL = os.path.join(BASE_DIR, "ml", "classifier", "model")

    # ── Ollama ────────────────────────────────────────────
    OLLAMA_BASE_URL  = "http://localhost:11434"
    OLLAMA_LLM_MODEL = "llama3"
    OLLAMA_EMB_MODEL = "nomic-embed-text"

    # ── Session ───────────────────────────────────────────
    PERMANENT_SESSION_LIFETIME = timedelta(hours=2)
    WTF_CSRF_ENABLED = True

    # ── Risk weights ──────────────────────────────────────
    RISK_WEIGHT_MISSING   = 0.6
    RISK_WEIGHT_KEYWORDS  = 0.4
