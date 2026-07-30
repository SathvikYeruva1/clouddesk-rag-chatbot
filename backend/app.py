"""
Flask server that serves the chat frontend and exposes a /api/chat endpoint
backed by the RAG pipeline in rag.py.

Run with: python app.py
Then open http://localhost:5001 in your browser.
"""

import os
from flask import Flask, request, jsonify, send_from_directory

from rag import ask

FRONTEND_FOLDER = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_FOLDER, static_url_path="")

# very small in-memory conversation store, keyed by a session id the frontend
# generates and sends with every request. Fine for a demo; not for production.
conversations = {}


@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    question = (data.get("message") or "").strip()
    session_id = data.get("session_id", "default")

    if not question:
        return jsonify({"answer": "Please type a question."}), 400

    history = conversations.get(session_id, [])

    try:
        answer = ask(question, history=history)
    except Exception as exc:  # noqa: BLE001 - surface the error to the demo UI
        return jsonify({"answer": f"Something went wrong: {exc}"}), 500

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})
    conversations[session_id] = history[-10:]  # keep last 10 turns only

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
