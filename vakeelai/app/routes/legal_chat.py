"""legal_chat.py route — Public legal chat, no login required"""
from flask import Blueprint, render_template, request, jsonify, session
import json

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/", methods=["GET"])
def index():
    from app.services.legal_chat import get_all_law_names
    laws = get_all_law_names()
    return render_template("chat/index.html", laws=laws)

@chat_bp.route("/send", methods=["POST"])
def send():
    data        = request.json
    message     = data.get("message", "").strip()
    history     = data.get("history", [])

    if not message:
        return jsonify({"error": "Empty message"}), 400

    from app.services.legal_chat import chat_with_law
    result = chat_with_law(message, history)
    return jsonify(result)

@chat_bp.route("/law/<law_name>")
def law_detail(law_name):
    from app.services.legal_chat import get_law_info, get_all_law_names
    info = get_law_info(law_name)
    laws = get_all_law_names()
    return render_template("chat/law_detail.html", law=info, law_name=law_name, laws=laws)
