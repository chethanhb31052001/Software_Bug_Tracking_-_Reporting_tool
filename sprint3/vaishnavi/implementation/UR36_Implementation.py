import hashlib
import sqlite3
from datetime import datetime, timedelta, timezone

connection = sqlite3.connect(":memory:")

connection.execute("""
    CREATE TABLE auth_tokens (
        token_hash TEXT PRIMARY KEY,
        user_id INTEGER,
        expires_at TEXT
    )
""")


def create_token(token, user_id, minutes=30):
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    expiry = datetime.now(timezone.utc) + timedelta(
        minutes=minutes
    )

    connection.execute(
        "INSERT INTO auth_tokens VALUES (?, ?, ?)",
        (token_hash, user_id, expiry.isoformat())
    )
    connection.commit()


def validate_token(token):
    if not token:
        return 401, "Authentication required"

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    session = connection.execute(
        """
        SELECT user_id, expires_at
        FROM auth_tokens
        WHERE token_hash = ?
        """,
        (token_hash,)
    ).fetchone()

    if session is None:
        return 401, "Invalid token"

    expiry = datetime.fromisoformat(session[1])

    if expiry <= datetime.now(timezone.utc):
        return 401, "Token expired"

    return 200, "Authentication successful"


if __name__ == "__main__":
    create_token("valid-test-token", 1)
    create_token("expired-test-token", 2, -1)

    print("UR36 - Authentication Testing")

    print("Valid token:", validate_token("valid-test-token"))
    print("Missing token:", validate_token(None))
    print("Invalid token:", validate_token("wrong-token"))
    print("Expired token:", validate_token("expired-test-token"))

    connection.close()
