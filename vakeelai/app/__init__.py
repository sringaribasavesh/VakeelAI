from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from config import Config
import os

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "info"


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # ── Ensure folders exist ───────────────────────────────────
    for folder in [
        app.config["UPLOAD_FOLDER"],
        app.config["CHROMA_PATH"],
        app.config["DRAFTS_FOLDER"],
        os.path.join(app.root_path, "..", "instance"),
        os.path.join(app.root_path, "..", "logs"),
    ]:
        os.makedirs(folder, exist_ok=True)

    # ── Init extensions ───────────────────────────────────────
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # ── Register blueprints ───────────────────────────────────
    from app.routes.auth        import auth_bp
    from app.routes.dashboard   import dashboard_bp
    from app.routes.documents   import documents_bp
    from app.routes.qa          import qa_bp
    from app.routes.risk        import risk_bp
    from app.routes.draft       import draft_bp
    from app.routes.admin       import admin_bp
    from app.routes.simplifier  import simplifier_bp
    from app.routes.comparator  import comparator_bp
    from app.routes.compliance  import compliance_bp
    from app.routes.lawyer_finder import lawyer_bp
    from app.routes.legal_chat    import chat_bp

    app.register_blueprint(auth_bp,       url_prefix="/auth")
    app.register_blueprint(dashboard_bp,  url_prefix="/dashboard")
    app.register_blueprint(documents_bp,  url_prefix="/documents")
    app.register_blueprint(qa_bp,         url_prefix="/qa")
    app.register_blueprint(risk_bp,       url_prefix="/risk")
    app.register_blueprint(draft_bp,      url_prefix="/draft")
    app.register_blueprint(admin_bp,      url_prefix="/admin")
    app.register_blueprint(simplifier_bp, url_prefix="/simplifier")
    app.register_blueprint(comparator_bp, url_prefix="/comparator")
    app.register_blueprint(compliance_bp, url_prefix="/compliance")
    app.register_blueprint(lawyer_bp,     url_prefix="/lawyer")
    app.register_blueprint(chat_bp,       url_prefix="/chat")

    # ── Home redirect ─────────────────────────────────────────
    from flask import redirect, url_for, render_template
    from flask_login import current_user

    @app.route("/")
    def home():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard.index"))
        return redirect(url_for("auth.login"))

    # ── Error handlers ────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    # ── Create DB tables ──────────────────────────────────────
    with app.app_context():
        from app.models import user, document, clause   # noqa: F401
        db.create_all()

    return app
