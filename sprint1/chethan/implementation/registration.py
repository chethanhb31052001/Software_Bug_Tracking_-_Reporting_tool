
"""UR01: Individual account registration implementation."""

import hashlib
import hmac
import os
import sqlite3


class Registration:
    """Handles account registration and password storage."""

    ITERATIONS = 200_000

    def __init__(self, database_path):
        self.database_path = database_path
        self._initialise_database()

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def _initialise_database(self):
        connection = self._connect()
        try:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL
                )
                """
            )
            connection.commit()
        finally:
            connection.close()

    @staticmethod
    def _hash_password(password):
        salt = os.urandom(16)
        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            Registration.ITERATIONS
        )
        return f"{salt.hex()}${password_hash.hex()}"

    @staticmethod
    def verify_password(password, stored_hash):
        try:
            salt_hex, hash_hex = stored_hash.split("$")
            salt = bytes.fromhex(salt_hex)
            expected_hash = bytes.fromhex(hash_hex)
        except (ValueError, AttributeError):
            return False

        actual_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            Registration.ITERATIONS
        )
        return hmac.compare_digest(actual_hash, expected_hash)

    def register(self, name, email, password):
        """Register a user and return an HTTP-style status."""

        if not all(isinstance(value, str) for value in (
            name, email, password
        )):
            return {"status": 400, "error": "All fields must be text."}

        name = name.strip()
        email = email.strip().lower()

        if not name or "@" not in email or len(password) < 8:
            return {"status": 400, "error": "Invalid registration details."}

        connection = self._connect()
        try:
            cursor = connection.execute(
                """
                INSERT INTO users (name, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (name, email, self._hash_password(password))
            )
            connection.commit()

            return {
                "status": 201,
                "id": cursor.lastrowid,
                "name": name,
                "email": email,
                "role": "reporter"
            }

        except sqlite3.IntegrityError:
            return {
                "status": 409,
                "error": "That email is already registered."
            }

        finally:
            connection.close()

    def get_user(self, email):
        """Retrieve a registered account."""

        connection = self._connect()
        try:
            row = connection.execute(
                """
                SELECT id, name, email, password_hash
                FROM users WHERE email = ?
                """,
                (email.strip().lower(),)
            ).fetchone()

            if row is None:
                return None

            return {
                "id": row[0],
                "name": row[1],
                "email": row[2],
                "password_hash": row[3]
            }
        finally:
            connection.close()


