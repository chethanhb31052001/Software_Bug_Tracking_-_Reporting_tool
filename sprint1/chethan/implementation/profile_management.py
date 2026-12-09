
"""UR04 and UR05: Individual profile management implementation."""

import hashlib
import sqlite3
from datetime import datetime, timezone


class ProfileManagement:

    def __init__(self, database_path):
        self.database_path = str(database_path)
        self._initialise_database()

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def _initialise_database(self):
        connection = self._connect()
        try:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'reporter'
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS auth_tokens (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    token_hash TEXT NOT NULL UNIQUE,
                    expires_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)

            connection.commit()
        finally:
            connection.close()

    @staticmethod
    def _hash_token(token):
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def _authenticate(self, authorization):
        if not isinstance(authorization, str) or not authorization.startswith("Bearer "):
            return None, {"error": "Log in to view your profile."}, 401

        token = authorization[len("Bearer "):].strip()
        token_hash = self._hash_token(token)

        connection = self._connect()
        connection.row_factory = sqlite3.Row

        try:
            session = connection.execute(
                """
                SELECT user_id, expires_at
                FROM auth_tokens
                WHERE token_hash = ?
                """,
                (token_hash,)
            ).fetchone()

            if session is None:
                return None, {"error": "Invalid login token."}, 401

            if datetime.fromisoformat(session["expires_at"]) <= datetime.now(timezone.utc):
                return None, {"error": "Login token has expired."}, 401

            return session["user_id"], None, None
        finally:
            connection.close()

    def view_profile(self, authorization):
        user_id, error, status = self._authenticate(authorization)

        if error:
            return {"status": status, "body": error}

        connection = self._connect()
        connection.row_factory = sqlite3.Row

        try:
            user = connection.execute(
                """
                SELECT id, name, email, role
                FROM users
                WHERE id = ?
                """,
                (user_id,)
            ).fetchone()

            if user is None:
                return {
                    "status": 404,
                    "body": {"error": "User account not found."}
                }

            return {"status": 200, "body": dict(user)}
        finally:
            connection.close()

    def update_profile(self, authorization, data):
        if not isinstance(data, dict):
            return {
                "status": 400,
                "body": {"error": "Send a JSON object."}
            }

        name = data.get("name")

        if not isinstance(name, str) or not name.strip():
            return {
                "status": 400,
                "body": {"error": "Enter a non-empty name."}
            }

        user_id, error, status = self._authenticate(authorization)

        if error:
            return {"status": status, "body": error}

        updated_name = name.strip()

        connection = self._connect()

        try:
            connection.execute(
                "UPDATE users SET name = ? WHERE id = ?",
                (updated_name, user_id)
            )
            connection.commit()

            return {
                "status": 200,
                "body": {
                    "id": user_id,
                    "name": updated_name,
                    "message": "Profile updated."
                }
            }
        finally:
            connection.close()
