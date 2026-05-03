"""draft.py"""
import os
from flask import (Blueprint, render_template, request,
                   flash, send_file, current_app)
from flask_login import login_required, current_user
from app.services.draft_generator import generate_draft, save_draft_as_docx, DRAFT_TYPES

draft_bp = Blueprint("draft", __name__)

@draft_bp.route("/", methods=["GET", "POST"])
@login_required
def create():
    result = None
    if request.method == "POST":
        draft_type = request.form.get("draft_type", "nda")
        party_a    = request.form.get("party_a",    "").strip()
        party_b    = request.form.get("party_b",    "").strip()
        purpose    = request.form.get("purpose",    "").strip()
        extra      = request.form.get("extra_info", "").strip()

        if not all([party_a, party_b, purpose]):
            flash("Party A, Party B, and Purpose are required.", "warning")
        else:
            result = generate_draft(draft_type, party_a, party_b, purpose, extra)
            flash("Draft generated successfully!", "success")

    return render_template("draft/create.html", draft_types=DRAFT_TYPES, result=result)


@draft_bp.route("/download", methods=["POST"])
@login_required
def download():
    content    = request.form.get("content", "")
    title      = request.form.get("title",   "Legal Agreement")
    output_dir = current_app.config["DRAFTS_FOLDER"]
    file_path  = save_draft_as_docx(content, title, output_dir)
    return send_file(file_path, as_attachment=True,
                     download_name=os.path.basename(file_path))
