"""admin.py"""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models.user     import User
from app.models.document import Document
from app.models.clause   import Clause
from functools import wraps

admin_bp = Blueprint("admin", __name__)

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Admin access required.", "danger")
            return redirect(url_for("dashboard.index"))
        return f(*args, **kwargs)
    return decorated


@admin_bp.route("/")
@login_required
@admin_required
def index():
    users     = User.query.order_by(User.created_at.desc()).all()
    total_docs = Document.query.count()
    total_clauses = Clause.query.count()
    stats = {
        "users":         User.query.count(),
        "documents":     total_docs,
        "clauses":       total_clauses,
        "high_risk_docs": Document.query.filter_by(risk_level="High").count(),
    }
    return render_template("admin/index.html", users=users, stats=stats)


@admin_bp.route("/toggle_user/<int:user_id>", methods=["POST"])
@login_required
@admin_required
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash("Cannot deactivate yourself.", "warning")
    else:
        user.is_active = not user.is_active
        db.session.commit()
        status = "activated" if user.is_active else "deactivated"
        flash(f"User {user.username} {status}.", "success")
    return redirect(url_for("admin.index"))


@admin_bp.route("/make_admin/<int:user_id>", methods=["POST"])
@login_required
@admin_required
def make_admin(user_id):
    user = User.query.get_or_404(user_id)
    user.role = "admin" if user.role == "user" else "user"
    db.session.commit()
    flash(f"{user.username} role changed to {user.role}.", "success")
    return redirect(url_for("admin.index"))
