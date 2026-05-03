"""qa.py"""
from flask import Blueprint, render_template, request, flash
from flask_login import login_required, current_user
from app.models.document import Document

qa_bp = Blueprint("qa", __name__)

@qa_bp.route("/<int:doc_id>", methods=["GET", "POST"])
@login_required
def ask(doc_id):
    doc    = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()
    result = None

    if request.method == "POST":
        query = request.form.get("query", "").strip()
        if not query:
            flash("Please enter a question.", "warning")
        elif doc.status != "ready":
            flash("Document is not yet processed.", "warning")
        else:
            from app.services.rag import answer_legal_query
            result = answer_legal_query(query, doc_id)

    return render_template("qa/ask.html", doc=doc, result=result)
