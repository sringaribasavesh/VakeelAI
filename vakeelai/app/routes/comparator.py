"""comparator.py - Compare two contracts"""
from flask import Blueprint, render_template, request, flash
from flask_login import login_required, current_user
from app.models.document import Document

comparator_bp = Blueprint("comparator", __name__)

@comparator_bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    docs   = Document.query.filter_by(user_id=current_user.id, status="ready").all()
    result = None
    if request.method == "POST":
        doc1_id = request.form.get("doc1_id", type=int)
        doc2_id = request.form.get("doc2_id", type=int)
        if not doc1_id or not doc2_id or doc1_id == doc2_id:
            flash("Please select two different documents.", "warning")
        else:
            doc1 = Document.query.filter_by(id=doc1_id, user_id=current_user.id).first_or_404()
            doc2 = Document.query.filter_by(id=doc2_id, user_id=current_user.id).first_or_404()
            from app.services.contract_comparator import compare_contracts
            result = compare_contracts(doc1_id, doc2_id, doc1.original_name, doc2.original_name)
    return render_template("comparator/index.html", docs=docs, result=result)
