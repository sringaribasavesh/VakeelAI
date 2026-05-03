import os
import uuid
from datetime import datetime
from flask import (Blueprint, render_template, redirect, url_for,
                   flash, request, current_app, jsonify)
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models.document import Document
from app.models.clause   import Clause

documents_bp = Blueprint("documents", __name__)


def _allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in current_app.config["ALLOWED_EXTENSIONS"]
    )


@documents_bp.route("/")
@login_required
def index():
    docs = Document.query.filter_by(user_id=current_user.id)\
                         .order_by(Document.uploaded_at.desc()).all()
    return render_template("documents/index.html", docs=docs)


@documents_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload():
    if request.method == "POST":
        if "file" not in request.files:
            flash("No file selected.", "danger")
            return redirect(request.url)

        file = request.files["file"]
        if file.filename == "":
            flash("No file selected.", "danger")
            return redirect(request.url)

        if not _allowed_file(file.filename):
            flash("Only PDF and DOCX files are allowed.", "danger")
            return redirect(request.url)

        # ── Save file ────────────────────────────────────────────────────────
        original_name = secure_filename(file.filename)
        unique_name   = f"{uuid.uuid4().hex}_{original_name}"
        upload_dir    = current_app.config["UPLOAD_FOLDER"]
        os.makedirs(upload_dir, exist_ok=True)
        file_path     = os.path.join(upload_dir, unique_name)
        file.save(file_path)
        file_size = os.path.getsize(file_path)
        file_type = original_name.rsplit(".", 1)[1].lower()

        # ── Create DB record ─────────────────────────────────────────────────
        doc = Document(
            user_id       = current_user.id,
            filename      = unique_name,
            original_name = original_name,
            file_path     = file_path,
            file_type     = file_type,
            file_size     = file_size,
            status        = "uploaded",
        )
        db.session.add(doc)
        db.session.commit()
        flash(f"'{original_name}' uploaded successfully!", "success")
        return redirect(url_for("documents.process", doc_id=doc.id))

    return render_template("documents/upload.html")


@documents_bp.route("/process/<int:doc_id>")
@login_required
def process(doc_id):
    doc = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()

    if doc.status == "ready":
        flash("Document already processed.", "info")
        return redirect(url_for("documents.view", doc_id=doc_id))

    try:
        doc.status = "processing"
        db.session.commit()

        # ── Step 1: Segment clauses ──────────────────────────────────────────
        from app.services.clause_segmenter import segment_clauses
        raw_clauses = segment_clauses(doc.file_path)

        # ── Step 2: Classify clauses ─────────────────────────────────────────
        from app.services.classifier import classify_clause
        clause_objects = []
        classify_dicts = []

        for raw in raw_clauses:
            result = classify_clause(raw["text"])
            clause_obj = Clause(
                document_id  = doc.id,
                clause_index = raw["index"],
                title        = raw["title"],
                text         = raw["text"],
                page_number  = raw["page"],
                label        = result["label"],
                confidence   = result["confidence"],
            )
            db.session.add(clause_obj)
            clause_objects.append(clause_obj)
            classify_dicts.append({**raw, "label": result["label"]})

        db.session.flush()  # get IDs

        # ── Step 3: Embed and store in ChromaDB ──────────────────────────────
        from app.services.embedder import embed_and_store
        chroma_ids = embed_and_store(classify_dicts, doc.id)

        for clause_obj, cid in zip(clause_objects, chroma_ids):
            clause_obj.chroma_id = cid

        # ── Step 4: Risk analysis ─────────────────────────────────────────────
        from app.services.risk_analyzer import analyze_risk
        risk_result = analyze_risk(clause_objects)
        doc.risk_score = risk_result["risk_score"]
        doc.risk_level = risk_result["risk_level"]

        doc.status       = "ready"
        doc.processed_at = datetime.utcnow()
        db.session.commit()

        flash(f"Document processed! Found {len(raw_clauses)} clauses. "
              f"Risk: {doc.risk_level}.", "success")

    except Exception as e:
        doc.status = "failed"
        db.session.commit()
        flash(f"Processing failed: {str(e)}", "danger")
        print(f"[Process Error] {e}")

    return redirect(url_for("documents.view", doc_id=doc_id))


@documents_bp.route("/view/<int:doc_id>")
@login_required
def view(doc_id):
    doc     = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()
    clauses = Clause.query.filter_by(document_id=doc_id)\
                          .order_by(Clause.clause_index).all()
    return render_template("documents/view.html", doc=doc, clauses=clauses)


@documents_bp.route("/delete/<int:doc_id>", methods=["POST"])
@login_required
def delete(doc_id):
    doc = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()
    try:
        from app.services.embedder import delete_document_embeddings
        delete_document_embeddings(doc.id)
    except Exception:
        pass
    if os.path.exists(doc.file_path):
        os.remove(doc.file_path)
    db.session.delete(doc)
    db.session.commit()
    flash("Document deleted.", "info")
    return redirect(url_for("documents.index"))
