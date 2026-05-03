from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.document import Document

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    docs = Document.query.filter_by(user_id=current_user.id)\
                         .order_by(Document.uploaded_at.desc())\
                         .limit(5).all()
    stats = {
        "total_docs":    Document.query.filter_by(user_id=current_user.id).count(),
        "ready_docs":    Document.query.filter_by(user_id=current_user.id, status="ready").count(),
        "high_risk":     Document.query.filter_by(user_id=current_user.id, risk_level="High").count(),
        "medium_risk":   Document.query.filter_by(user_id=current_user.id, risk_level="Medium").count(),
    }
    return render_template("dashboard/index.html", docs=docs, stats=stats)
