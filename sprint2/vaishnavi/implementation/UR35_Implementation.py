# UR35 - Export Bugs to CSV
# Contributor: Vaishnavi Morsu
# Sprint: 2

import csv
import io
import hashlib
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from flask import Flask, jsonify, request, Response

app = Flask(__name__)

DATABASE_PATH = Path(__file__).with_name("bug_tracker.db")


@app.get("/projects/<int:project_id>/bugs/export")
def export_project_bugs(project_id):

    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return jsonify({
            "error": "Log in to export project bugs."
        }), 401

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

        member = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()

        if member is None:
            return jsonify({
                "error": "You are not a member of this project."
            }), 403

        bugs = connection.execute(
            """
            SELECT id, title, description, reproduction_steps,
                   expected_result, actual_result, environment,
                   severity, priority, status, reporter_id,
                   assignee_id, created_at, updated_at
            FROM bugs
            WHERE project_id = ?
            ORDER BY id
            """,
            (project_id,)
        ).fetchall()

        output = io.StringIO()
        writer = csv.writer(output)

        writer.writerow(bugs[0].keys() if bugs else [
            "id", "title", "description", "reproduction_steps",
            "expected_result", "actual_result", "environment",
            "severity", "priority", "status", "reporter_id",
            "assignee_id", "created_at", "updated_at"
        ])

        for bug in bugs:
            writer.writerow([
                bug[column] for column in bug.keys()
            ])

        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={
                "Content-Disposition":
                    'attachment; filename="project_' +
                    str(project_id) + '_bugs.csv"'
            }
        )

    finally:
        connection.close()


if __name__ == "__main__":
    app.run()
