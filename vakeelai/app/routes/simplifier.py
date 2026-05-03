"""simplifier.py - Plain English explanation of clauses"""
from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.models.document import Document
from app.models.clause   import Clause

simplifier_bp = Blueprint("simplifier", __name__)

@simplifier_bp.route("/<int:doc_id>")
@login_required
def index(doc_id):
    doc     = Document.query.filter_by(id=doc_id, user_id=current_user.id).first_or_404()
    clauses = Clause.query.filter_by(document_id=doc_id).order_by(Clause.clause_index).all()
    return render_template("simplifier/index.html", doc=doc, clauses=clauses)

@simplifier_bp.route("/explain", methods=["POST"])
@login_required
def explain():
    clause_id = request.json.get("clause_id")
    clause    = Clause.query.get_or_404(clause_id)
    doc       = Document.query.filter_by(id=clause.document_id, user_id=current_user.id).first_or_404()
    from app.services.legal_simplifier import simplify_clause
    result = simplify_clause(clause.text, clause.title)
    return jsonify({"explanation": result, "title": clause.title})
