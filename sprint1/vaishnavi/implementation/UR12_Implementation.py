import hashlib
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from flask import Flask, request, jsonify

app = Flask(__name__)
DATABASE_PATH = Path(__file__).with_name("bug_tracker.db")


@app.get("/projects/<int:project_id>/members")
def list_project_members(project_id):
    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view project members."}), 401

    token = authorization[len("Bearer "):].strip()
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        session = connection.execute(
            "SELECT user_id, expires_at FROM auth_tokens WHERE token_hash = ?",
            (token_hash,)
        ).fetchone()

        if session is None:
            return jsonify({"error": "Invalid login token."}), 401

        if datetime.fromisoformat(session["expires_at"]) <= datetime.now(timezone.utc):
            return jsonify({"error": "Login token has expired."}), 401

        project = connection.execute(
            "SELECT id FROM projects WHERE id = ?",
            (project_id,)
        ).fetchone()

        if project is None:
            return jsonify({"error": "Project not found."}), 404

        requester = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()

        if requester is None:
            return jsonify({
                "error": "You are not a member of this project."
            }), 403

        members = connection.execute(
            """
            SELECT users.id, users.name, users.email
            FROM project_members
            JOIN users ON users.id = project_members.user_id
            WHERE project_members.project_id = ?
            ORDER BY users.id
            """,
            (project_id,)
        ).fetchall()

        return jsonify({
            "members": [dict(member) for member in members]
        }), 200

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(debug=True, port=5001)
