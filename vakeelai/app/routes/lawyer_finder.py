"""lawyer_finder.py - Find lawyers by location and case type"""
from flask import Blueprint, render_template, request, flash
from flask_login import login_required, current_user
from app.models.document import Document
from app.models.clause   import Clause

lawyer_bp = Blueprint("lawyer", __name__)

@lawyer_bp.route("/", methods=["GET", "POST"])
@login_required
def find():
    result   = None
    doc      = None
    doc_id   = request.args.get("doc_id", type=int)

    if doc_id:
        doc = Document.query.filter_by(id=doc_id, user_id=current_user.id).first()

    if request.method == "POST":
        locality   = request.form.get("locality",  "").strip()
        case_type  = request.form.get("case_type", "").strip()
        doc_id_f   = request.form.get("doc_id",    type=int)

        if not locality:
            flash("Please enter your city or locality.", "warning")
        else:
            clause_labels = []
            if doc_id_f:
                clauses       = Clause.query.filter_by(document_id=doc_id_f).all()
                clause_labels = [c.label for c in clauses if c.label]

            from app.services.lawyer_finder import find_lawyers
            result = find_lawyers(locality, case_type, clause_labels)

    return render_template("lawyer/find.html", result=result, doc=doc, doc_id=doc_id)
