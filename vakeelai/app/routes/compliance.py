"""compliance.py - Indian law compliance checker"""
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.document import Document
from app.models.clause   import Clause

compliance_bp = Blueprint("compliance", __name__)

@compliance_bp.route("/<int:doc_id>")
@login_required
def check(doc_id):
    doc     = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()
    clauses = Clause.query.filter_by(document_id=doc_id).all()
    from app.services.legal_news import check_compliance
    report  = check_compliance(clauses)
    return render_template("compliance/check.html", doc=doc, report=report)
