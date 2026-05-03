from flask import Blueprint, render_template, flash
from flask_login import login_required, current_user
from app.models.document import Document
from app.models.clause   import Clause
from app import db  # ✅ ADD THIS

risk_bp = Blueprint("risk", __name__)


@risk_bp.route("/<int:doc_id>")
@login_required
def report(doc_id):
    doc = Document.query.filter_by(
        id=doc_id,
        user_id=current_user.id
    ).first_or_404()

    clauses = Clause.query.filter_by(document_id=doc_id).all()

    if doc.status != "ready":
        flash("Document not yet processed.", "warning")
        return render_template("risk/report.html", doc=doc, risk=None)

    try:
        from app.services.risk_analyzer import analyze_risk
        risk = analyze_risk(clauses)

        # 🔥 ✅ CRITICAL FIX — sync with DB
        doc.risk_score = risk.get("risk_score")
        doc.risk_level = risk.get("risk_level")
        db.session.commit()

        # ✅ Sort clause risks
        if "clause_risks" in risk:
            risk["clause_risks"] = sorted(
                risk["clause_risks"],
                key=lambda x: x.get("risk_score", 0),
                reverse=True
            )

        # ✅ Count severity
        high_count = sum(
            1 for f in risk.get("flagged_keywords", [])
            if f.get("severity") == "High"
        )

        medium_count = sum(
            1 for f in risk.get("flagged_keywords", [])
            if f.get("severity") == "Medium"
        )

        # ✅ UI summary
        risk["summary"] = {
            "total_clauses": len(clauses),
            "high_risks": high_count,
            "medium_risks": medium_count,
        }

        # ✅ UI color
        level_color = {
            "Low": "green",
            "Medium": "orange",
            "High": "red"
        }
        risk["risk_color"] = level_color.get(risk.get("risk_level"), "gray")

    except Exception as e:
        print(f"[Risk Error]: {e}")
        flash("Error analyzing risk. Try again.", "danger")
        risk = None

    return render_template("risk/report.html", doc=doc, risk=risk)