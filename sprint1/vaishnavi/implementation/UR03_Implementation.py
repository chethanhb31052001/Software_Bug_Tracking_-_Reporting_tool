import hashlib
import sqlite3
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)
DATABASE_PATH = Path(__file__).with_name("bug_tracker.db")


@app.post("/auth/logout")
def logout():
    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return jsonify({"error": "A Bearer token is required."}), 401

    token = authorization[len("Bearer "):].strip()
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.execute(
            "DELETE FROM auth_tokens WHERE token_hash = ?",
            (token_hash,)
        )
        connection.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Token not found."}), 401

        return jsonify({"message": "Successfully signed out."}), 200

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(debug=True, port=5001)
