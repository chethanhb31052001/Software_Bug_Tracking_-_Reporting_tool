import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

DATABASE_PATH = "bugs.db"


@app.get("/projects/<int:project_id>/bugs/search")
def search_project_bugs(project_id):

    severity = request.args.get("severity", "").strip()
    priority = request.args.get("priority", "").strip()

    if severity and severity not in [
        "low", "medium", "high", "critical"
    ]:
        return jsonify({"error": "Invalid severity filter."}), 400

    if priority and priority not in [
        "low", "normal", "high", "urgent"
    ]:
        return jsonify({"error": "Invalid priority filter."}), 400

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        conditions = ["project_id = ?"]
        values = [project_id]

        if severity:
            conditions.append("severity = ?")
            values.append(severity)

        if priority:
            conditions.append("priority = ?")
            values.append(priority)

        query = """
            SELECT id, title, description, severity, priority,
                   status, reporter_id, assignee_id,
                   created_at, updated_at
            FROM bugs
            WHERE """ + " AND ".join(conditions) + """
            ORDER BY id
        """

        bugs = connection.execute(query, values).fetchall()

        return jsonify({
            "bugs": [dict(bug) for bug in bugs]
        }), 200

    finally:
        connection.close()


if __name__ == "__main__":
    app.run()
