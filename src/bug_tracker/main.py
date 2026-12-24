
import csv
import io
from flask import Flask, jsonify, request, Response
import hmac
import secrets
from datetime import datetime, timedelta, timezone
import hashlib
import os
import sqlite3
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
DATABASE_PATH = Path(__file__).with_name("bug_tracker.db")

def initialize_database():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'reporter'
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS bug_status_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            changed_by INTEGER NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (bug_id) REFERENCES bugs(id),
            FOREIGN KEY (changed_by) REFERENCES users(id)
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS auth_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token_hash TEXT NOT NULL UNIQUE,
            expires_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT NOT NULL DEFAULT '',
            created_by INTEGER NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (created_by) REFERENCES users(id)
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS project_members (
            project_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            PRIMARY KEY (project_id, user_id),
            FOREIGN KEY (project_id) REFERENCES projects(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            reporter_id INTEGER NOT NULL,
            assignee_id INTEGER,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            reproduction_steps TEXT NOT NULL DEFAULT '',
            expected_result TEXT NOT NULL DEFAULT '',
            actual_result TEXT NOT NULL DEFAULT '',
            environment TEXT NOT NULL DEFAULT '',
            severity TEXT NOT NULL DEFAULT 'medium',
            priority TEXT NOT NULL DEFAULT 'normal',
            status TEXT NOT NULL DEFAULT 'new',
            resolution TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES projects(id),
            FOREIGN KEY (reporter_id) REFERENCES users(id),
            FOREIGN KEY (assignee_id) REFERENCES users(id)
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS bug_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            comment_text TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (bug_id) REFERENCES bugs(id),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )
    # Backwards-compatible migration for account administration (UR40).
    user_columns = {row[1] for row in connection.execute("PRAGMA table_info(users)")}
    if "is_active" not in user_columns:
        connection.execute("ALTER TABLE users ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1")

    # An administrator can be bootstrapped by setting BOOTSTRAP_ADMIN_EMAIL
    # before starting the app. The account must already exist; public signup
    # never accepts a role field and cannot grant administrator privileges.
    bootstrap_email = os.environ.get("BOOTSTRAP_ADMIN_EMAIL", "").strip().lower()
    if bootstrap_email:
        connection.execute(
            "UPDATE users SET role = 'administrator' WHERE email = ? AND is_active = 1",
            (bootstrap_email,)
        )

    connection.commit()
    connection.close()

def hash_password(password):
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200_000
    )
    return f"{salt.hex()}${password_hash.hex()}"
def verify_password(password, stored_hash):
    try:
        salt_hex, expected_hash = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)
    except (ValueError, TypeError, AttributeError):
        return False
    actual_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200_000
    ).hex()
    return hmac.compare_digest(actual_hash, expected_hash)
@app.get("/")
def home():
    return jsonify({"message": "Bug Tracking API is running"})

@app.post("/users")
def create_user():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    name = data.get("name", "")
    email = data.get("email", "")
    password = data.get("password", "")
    if not all(isinstance(value, str) for value in (name, email, password)):
        return jsonify({"error": "Name, email, and password must be text."}), 400
    name = name.strip()
    email = email.strip().lower()
    if not name or "@" not in email or len(password) < 8:
        return jsonify({
            "error": "Enter a name, valid email, and password of at least 8 characters."
        }), 400
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        cursor = connection.execute(
            """
            INSERT INTO users (name, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (name, email, hash_password(password))
        )
        connection.commit()
        return jsonify({
            "id": cursor.lastrowid,
            "name": name,
            "email": email,
            "role": "reporter"
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "That email is already registered."}), 409
    finally:
        connection.close()
@app.post("/auth/login")
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    email = data.get("email", "")
    password = data.get("password", "")
    if not isinstance(email, str) or not isinstance(password, str):
        return jsonify({"error": "Email and password must be text."}), 400
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        user = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (email.strip().lower(),)
        ).fetchone()
        if user is None or not user["is_active"] or not verify_password(
            password,
            user["password_hash"]
        ):
            return jsonify({"error": "Invalid email or password."}), 401
        token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        expires_at = (
            datetime.now(timezone.utc) + timedelta(hours=24)
        ).isoformat()
        connection.execute(
            """
            INSERT INTO auth_tokens (user_id, token_hash, expires_at)
            VALUES (?, ?, ?)
            """,
            (user["id"], token_hash, expires_at)
        )
        connection.commit()
        return jsonify({
            "access_token": token,
            "token_type": "Bearer",
            "expires_at": expires_at
        }), 200
    finally:
        connection.close()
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
@app.post("/projects")
def create_project():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    name = data.get("name", "")
    description = data.get("description", "")
    if not isinstance(name, str) or not isinstance(description, str):
        return jsonify({"error": "Name and description must be text."}), 400
    name = name.strip()
    description = description.strip()
    if not name:
        return jsonify({"error": "Project name is required."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before creating a project."}), 401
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
        expiry = datetime.fromisoformat(session["expires_at"])
        if expiry <= datetime.now(timezone.utc):
            return jsonify({"error": "Login token has expired."}), 401
        cursor = connection.execute(
            """
            INSERT INTO projects (name, description, created_by)
            VALUES (?, ?, ?)
            """,
            (name, description, session["user_id"])
        )
        project_id = cursor.lastrowid
        connection.execute(
            """
            INSERT INTO project_members (project_id, user_id)
            VALUES (?, ?)
            """,
            (project_id, session["user_id"])
        )
        connection.commit()
        return jsonify({
            "id": project_id,
            "name": name,
            "description": description,
            "created_by": session["user_id"]
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "A project with that name already exists."}), 409

    finally:
        connection.close()
@app.post("/projects/<int:project_id>/bugs")
def create_bug(project_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    title = data.get("title", "")
    description = data.get("description", "")
    if not isinstance(title, str) or not isinstance(description, str):
        return jsonify({"error": "Title and description must be text."}), 400
    title = title.strip()
    description = description.strip()
    if not title or not description:
        return jsonify({"error": "Title and description are required."}), 400
    severity = data.get("severity", "medium")
    priority = data.get("priority", "normal")
    if severity not in ["low", "medium", "high", "critical"]:
        return jsonify({"error": "Invalid severity."}), 400
    if priority not in ["low", "normal", "high", "urgent"]:
        return jsonify({"error": "Invalid priority."}), 400
    optional_fields = {}
    for field in [
        "reproduction_steps",
        "expected_result",
        "actual_result",
        "environment"
    ]:
        value = data.get(field, "")
        if not isinstance(value, str):
            return jsonify({"error": field + " must be text."}), 400
        optional_fields[field] = value.strip()
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before submitting a bug."}), 401
    token = authorization[len("Bearer "):].strip()
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        session = connection.execute(
            "SELECT user_id, expires_at FROM auth_tokens WHERE token_hash = ?",
            (token_hash,)
        ).fetchone()
        if session is None:
            return jsonify({"error": "Invalid login token."}), 401
        expiry = datetime.fromisoformat(session["expires_at"])
        if expiry <= datetime.now(timezone.utc):
            return jsonify({"error": "Login token has expired."}), 401
        member = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()
        if member is None:
            return jsonify({"error": "You are not a member of this project."}), 403
        duplicate = connection.execute(
            """
            SELECT id FROM bugs
            WHERE project_id = ?
              AND lower(title) = lower(?)
              AND status NOT IN ('resolved', 'closed')
            LIMIT 1
            """,
            (project_id, title)
        ).fetchone()
        if duplicate:
            return jsonify({
                "error": "An open bug with this title already exists.",
                "duplicate_bug_id": duplicate["id"]
            }), 409
        cursor = connection.execute(
            """
            INSERT INTO bugs (
                project_id, reporter_id, title, description,
                reproduction_steps, expected_result, actual_result,
                environment, severity, priority
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                project_id,
                session["user_id"],
                title,
                description,
                optional_fields["reproduction_steps"],
                optional_fields["expected_result"],
                optional_fields["actual_result"],
                optional_fields["environment"],
                severity,
                priority
            )
        )
        connection.commit()
        return jsonify({
            "id": cursor.lastrowid,
            "project_id": project_id,
            "reporter_id": session["user_id"],
            "title": title,
            "description": description,
            "severity": severity,
            "priority": priority,
            "status": "new"
        }), 201
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs")
def list_project_bugs(project_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view project bugs."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bugs = connection.execute(
            """
            SELECT id, title, description, severity, priority, status,
                   reporter_id, assignee_id, created_at, updated_at
            FROM bugs
            WHERE project_id = ?
            ORDER BY id
            """,
            (project_id,)
        ).fetchall()
        return jsonify({"bugs": [dict(bug) for bug in bugs]}), 200
    finally:
        connection.close()
@app.patch("/projects/<int:project_id>/bugs/<int:bug_id>/status")
def update_bug_status(project_id, bug_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    status = data.get("status")
    allowed_statuses = ["new", "in_progress", "resolved", "closed"]
    if status not in allowed_statuses:
        return jsonify({
            "error": "Status must be new, in_progress, resolved, or closed."
        }), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before updating a bug."}), 401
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
        expiry = datetime.fromisoformat(session["expires_at"])
        if expiry <= datetime.now(timezone.utc):
            return jsonify({"error": "Login token has expired."}), 401
        member = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()
        if member is None:
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            """
            SELECT id, status FROM bugs
            WHERE id = ? AND project_id = ?
            """,
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        old_status = bug["status"]
        connection.execute(
            """
            UPDATE bugs
            SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND project_id = ?
            """,
            (status, bug_id, project_id)
        )
        if old_status != status:
            connection.execute(
                """
                INSERT INTO bug_status_history
                    (bug_id, changed_by, old_status, new_status)
                VALUES (?, ?, ?, ?)
                """,
                (bug_id, session["user_id"], old_status, status)
            )
        connection.commit()
        return jsonify({
            "id": bug_id,
            "project_id": project_id,
            "status": status
        }), 200
    finally:
        connection.close()
@app.patch("/projects/<int:project_id>/bugs/<int:bug_id>/assignee")
def assign_bug(project_id, bug_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    if "assignee_id" not in data:
        return jsonify({
            "error": "assignee_id is required (use null to clear the assignment)."
        }), 400
    assignee_id = data.get("assignee_id")
    if assignee_id is not None and (
        isinstance(assignee_id, bool) or not isinstance(assignee_id, int)
    ):
        return jsonify({"error": "assignee_id must be a user ID or null."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before assigning a bug."}), 401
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
        expiry = datetime.fromisoformat(session["expires_at"])
        if expiry <= datetime.now(timezone.utc):
            return jsonify({"error": "Login token has expired."}), 401
        requester = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()
        if requester is None:
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        if assignee_id is not None:
            assignee = connection.execute(
                """
                SELECT 1 FROM project_members
                WHERE project_id = ? AND user_id = ?
                """,
                (project_id, assignee_id)
            ).fetchone()
            if assignee is None:
                return jsonify({
                    "error": "The assignee must be a member of this project."
                }), 400
        connection.execute(
            """
            UPDATE bugs
            SET assignee_id = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND project_id = ?
            """,
            (assignee_id, bug_id, project_id)
        )
        connection.commit()
        return jsonify({
            "id": bug_id,
            "project_id": project_id,
            "assignee_id": assignee_id
        }), 200
    finally:
        connection.close()
@app.post("/projects/<int:project_id>/bugs/<int:bug_id>/comments")
def add_bug_comment(project_id, bug_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    comment_text = data.get("comment_text", "")
    if not isinstance(comment_text, str) or not comment_text.strip():
        return jsonify({"error": "Comment text is required."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before commenting."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        cursor = connection.execute(
            """
            INSERT INTO bug_comments (bug_id, user_id, comment_text)
            VALUES (?, ?, ?)
            """,
            (bug_id, session["user_id"], comment_text.strip())
        )
        connection.commit()
        return jsonify({
            "id": cursor.lastrowid,
            "bug_id": bug_id,
            "user_id": session["user_id"],
            "comment_text": comment_text.strip()
        }), 201
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs/<int:bug_id>/comments")
def list_bug_comments(project_id, bug_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view comments."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        comments = connection.execute(
            """
            SELECT id, bug_id, user_id, comment_text, created_at
            FROM bug_comments
            WHERE bug_id = ?
            ORDER BY id
            """,
            (bug_id,)
        ).fetchall()
        return jsonify({"comments": [dict(comment) for comment in comments]}), 200
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs/<int:bug_id>")
def get_bug(project_id, bug_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view this bug."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            """
            SELECT id, project_id, reporter_id, assignee_id, title,
                   description, reproduction_steps, expected_result,
                   actual_result, environment, severity, priority,
                   status, resolution, created_at, updated_at
            FROM bugs
            WHERE id = ? AND project_id = ?
            """,
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        return jsonify(dict(bug)), 200
    finally:
        connection.close()
@app.patch("/projects/<int:project_id>/bugs/<int:bug_id>")
def edit_bug(project_id, bug_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    editable_fields = [
        "title",
        "description",
        "reproduction_steps",
        "expected_result",
        "actual_result",
        "environment",
        "severity",
        "priority"
    ]
    updates = {field: data[field] for field in editable_fields if field in data}
    if not updates:
        return jsonify({"error": "Provide at least one field to update."}), 400
    for field, value in updates.items():
        if not isinstance(value, str):
            return jsonify({"error": field + " must be text."}), 400
        updates[field] = value.strip()
    if "title" in updates and not updates["title"]:
        return jsonify({"error": "Title cannot be empty."}), 400
    if "description" in updates and not updates["description"]:
        return jsonify({"error": "Description cannot be empty."}), 400
    if "severity" in updates and updates["severity"] not in [
        "low", "medium", "high", "critical"
    ]:
        return jsonify({"error": "Invalid severity."}), 400
    if "priority" in updates and updates["priority"] not in [
        "low", "normal", "high", "urgent"
    ]:
        return jsonify({"error": "Invalid priority."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before editing a bug."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bug = connection.execute(
            "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
            (bug_id, project_id)
        ).fetchone()
        if bug is None:
            return jsonify({"error": "Bug not found in this project."}), 404
        assignments = ", ".join(
            field + " = ?" for field in updates
        )
        values = list(updates.values()) + [datetime.now(timezone.utc).isoformat()]
        values.extend([bug_id, project_id])
        connection.execute(
            "UPDATE bugs SET " + assignments +
            ", updated_at = ? WHERE id = ? AND project_id = ?",
            values
        )
        connection.commit()
        return jsonify({
            "message": "Bug report updated.",
            "id": bug_id,
            "updated_fields": updates
        }), 200
    finally:
        connection.close()
@app.post("/projects/<int:project_id>/members")
def add_project_member(project_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    email = data.get("email")
    if not isinstance(email, str) or not email.strip():
        return jsonify({"error": "Enter the member's email address."}), 400
    email = email.strip().lower()
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before adding a member."}), 401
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
            "SELECT created_by FROM projects WHERE id = ?",
            (project_id,)
        ).fetchone()
        if project is None:
            return jsonify({"error": "Project not found."}), 404
        if project["created_by"] != session["user_id"]:
            return jsonify({
                "error": "Only the project creator can add members."
            }), 403
        user = connection.execute(
            "SELECT id, name, email FROM users WHERE email = ?",
            (email,)
        ).fetchone()
        if user is None:
            return jsonify({"error": "No registered user has that email."}), 404
        existing_member = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, user["id"])
        ).fetchone()
        if existing_member is not None:
            return jsonify({"error": "That user is already a project member."}), 409
        connection.execute(
            """
            INSERT INTO project_members (project_id, user_id)
            VALUES (?, ?)
            """,
            (project_id, user["id"])
        )
        connection.commit()
        return jsonify({
            "project_id": project_id,
            "user_id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }), 201
    finally:
        connection.close()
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
            return jsonify({"error": "You are not a member of this project."}), 403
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
        return jsonify({"members": [dict(member) for member in members]}), 200
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs/search")
def search_project_bugs(project_id):
    search_text = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    severity = request.args.get("severity", "").strip()
    priority = request.args.get("priority", "").strip()
    if status and status not in ["new", "in_progress", "resolved", "closed"]:
        return jsonify({"error": "Invalid status filter."}), 400
    if severity and severity not in ["low", "medium", "high", "critical"]:
        return jsonify({"error": "Invalid severity filter."}), 400
    if priority and priority not in ["low", "normal", "high", "urgent"]:
        return jsonify({"error": "Invalid priority filter."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to search project bugs."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        conditions = ["project_id = ?"]
        values = [project_id]
        if search_text:
            # instr() treats user input literally (unlike LIKE wildcards) and
            # LOWER() makes matching case-insensitive for ordinary text.
            conditions.append(
                "(instr(lower(title), lower(?)) > 0 OR "
                "instr(lower(description), lower(?)) > 0)"
            )
            values.extend([search_text, search_text])
        if status:
            conditions.append("status = ?")
            values.append(status)
        if severity:
            conditions.append("severity = ?")
            values.append(severity)
        if priority:
            conditions.append("priority = ?")
            values.append(priority)
        query = """
            SELECT id, title, description, severity, priority, status,
                   reporter_id, assignee_id, created_at, updated_at
            FROM bugs
            WHERE """ + " AND ".join(conditions) + """
            ORDER BY id
        """
        bugs = connection.execute(query, values).fetchall()
        return jsonify({"bugs": [dict(bug) for bug in bugs]}), 200
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/reports/summary")
def project_bug_summary(project_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view the project report."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        total = connection.execute(
            "SELECT COUNT(*) AS count FROM bugs WHERE project_id = ?",
            (project_id,)
        ).fetchone()["count"]
        status_rows = connection.execute(
            """
            SELECT status, COUNT(*) AS count
            FROM bugs
            WHERE project_id = ?
            GROUP BY status
            """,
            (project_id,)
        ).fetchall()
        severity_rows = connection.execute(
            """
            SELECT severity, COUNT(*) AS count
            FROM bugs
            WHERE project_id = ?
            GROUP BY severity
            """,
            (project_id,)
        ).fetchall()
        by_status = {
            value: 0 for value in ("new", "in_progress", "resolved", "closed")
        }
        by_status.update({row["status"]: row["count"] for row in status_rows})
        by_severity = {
            value: 0 for value in ("low", "medium", "high", "critical")
        }
        by_severity.update({row["severity"]: row["count"] for row in severity_rows})
        return jsonify({
            "project_id": project_id,
            "total_bugs": total,
            "by_status": by_status,
            "by_severity": by_severity
        }), 200
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs/assigned-to-me")
def list_my_assigned_bugs(project_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view your assigned bugs."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
        bugs = connection.execute(
            """
            SELECT id, title, description, severity, priority, status,
                   reporter_id, assignee_id, created_at, updated_at
            FROM bugs
            WHERE project_id = ? AND assignee_id = ?
            ORDER BY id
            """,
            (project_id, session["user_id"])
        ).fetchall()
        return jsonify({"bugs": [dict(bug) for bug in bugs]}), 200
    finally:
        connection.close()
@app.get("/projects")
def list_my_projects():
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view your projects."}), 401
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
        projects = connection.execute(
            """
            SELECT projects.id, projects.name, projects.description,
                   projects.created_by, projects.created_at
            FROM projects
            JOIN project_members
              ON project_members.project_id = projects.id
            WHERE project_members.user_id = ?
            ORDER BY projects.id
            """,
            (session["user_id"],)
        ).fetchall()
        return jsonify({"projects": [dict(project) for project in projects]}), 200
    finally:
        connection.close()
@app.get("/users/me")
def get_my_profile():
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view your profile."}), 401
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
        user = connection.execute(
            "SELECT id, name, email, role FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()
        if user is None:
            return jsonify({"error": "User account not found."}), 404
        return jsonify(dict(user)), 200
    finally:
        connection.close()
@app.patch("/users/me")
def update_my_profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Enter a non-empty name."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to update your profile."}), 401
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
        connection.execute(
            "UPDATE users SET name = ? WHERE id = ?",
            (name.strip(), session["user_id"])
        )
        connection.commit()
        return jsonify({
            "id": session["user_id"],
            "name": name.strip(),
            "message": "Profile updated."
        }), 200
    finally:
        connection.close()
@app.delete("/projects/<int:project_id>/members/<int:user_id>")
def remove_project_member(project_id, user_id):
            authorization = request.headers.get("Authorization", "")
            if not authorization.startswith("Bearer "):
                return jsonify({"error": "Log in before removing a member."}), 401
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
                    "SELECT created_by FROM projects WHERE id = ?",
                    (project_id,)
                ).fetchone()
                if project is None:
                    return jsonify({"error": "Project not found."}), 404
                if project["created_by"] != session["user_id"]:
                    return jsonify({
                        "error": "Only the project creator can remove members."
                    }), 403
                if user_id == project["created_by"]:
                    return jsonify({"error": "The project creator cannot be removed."}), 400
                member = connection.execute(
                    """
                    SELECT 1 FROM project_members
                    WHERE project_id = ? AND user_id = ?
                    """,
                    (project_id, user_id)
                ).fetchone()
                if member is None:
                    return jsonify({"error": "That user is not a project member."}), 404
                open_bugs = connection.execute(
                    """
                    SELECT COUNT(*) AS count FROM bugs
                    WHERE project_id = ?
                      AND assignee_id = ?
                      AND status NOT IN ('resolved', 'closed')
                    """,
                    (project_id, user_id)
                ).fetchone()["count"]
                if open_bugs:
                    return jsonify({
                        "error": "Reassign this member's open bugs before removing them.",
                        "open_assigned_bugs": open_bugs
                    }), 409
                connection.execute(
                    """
                    DELETE FROM project_members
                    WHERE project_id = ? AND user_id = ?
                    """,
                    (project_id, user_id)
                )
                connection.commit()
                return jsonify({
                    "message": "Project member removed.",
                    "project_id": project_id,
                    "user_id": user_id
                }), 200
            finally:
                connection.close()
@app.patch("/projects/<int:project_id>")
def update_project(project_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    updates = {}
    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return jsonify({"error": "Project name cannot be empty."}), 400
        updates["name"] = data["name"].strip()
    if "description" in data:
        if not isinstance(data["description"], str):
            return jsonify({"error": "Project description must be text."}), 400
        updates["description"] = data["description"].strip()
    if not updates:
        return jsonify({"error": "Provide a name or description to update."}), 400
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in before editing a project."}), 401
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
            "SELECT created_by FROM projects WHERE id = ?",
            (project_id,)
        ).fetchone()
        if project is None:
            return jsonify({"error": "Project not found."}), 404
        if project["created_by"] != session["user_id"]:
            return jsonify({
                "error": "Only the project creator can edit the project."
            }), 403
        assignments = ", ".join(field + " = ?" for field in updates)
        values = list(updates.values()) + [project_id]
        connection.execute(
            "UPDATE projects SET " + assignments + " WHERE id = ?",
            values
        )
        connection.commit()
        return jsonify({
            "message": "Project updated.",
            "id": project_id,
            "updated_fields": updates
        }), 200
    except sqlite3.IntegrityError:
        return jsonify({"error": "A project with that name already exists."}), 409
    finally:
        connection.close()
@app.get("/projects/<int:project_id>")
def get_project(project_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to view this project."}), 401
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
            """
            SELECT id, name, description, created_by, created_at
            FROM projects
            WHERE id = ?
            """,
            (project_id,)
        ).fetchone()
        if project is None:
            return jsonify({"error": "Project not found."}), 404
        member = connection.execute(
            """
            SELECT 1 FROM project_members
            WHERE project_id = ? AND user_id = ?
            """,
            (project_id, session["user_id"])
        ).fetchone()
        if member is None:
            return jsonify({"error": "You are not a member of this project."}), 403
        return jsonify(dict(project)), 200
    finally:
        connection.close()
@app.get("/projects/<int:project_id>/bugs/export")
def export_project_bugs(project_id):
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return jsonify({"error": "Log in to export project bugs."}), 401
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
            return jsonify({"error": "You are not a member of this project."}), 403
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
            writer.writerow([bug[column] for column in bug.keys()])
        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={
                "Content-Disposition":
                    'attachment; filename="project_' + str(project_id) + '_bugs.csv"'
            }
        )
    finally:
        connection.close()

# ---------------------------------------------------------------------------
# UR40 — Administrator account and role management
# ---------------------------------------------------------------------------

SUPPORTED_USER_ROLES = {"reporter", "developer", "project_manager", "administrator"}


def _require_administrator(connection):
    """Return the authenticated administrator row, or a Flask error response."""
    authorization = request.headers.get("Authorization", "")
    if not authorization.startswith("Bearer "):
        return None, (jsonify({"error": "Administrator authentication is required."}), 401)
    token = authorization[len("Bearer "):].strip()
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    session = connection.execute(
        "SELECT user_id, expires_at FROM auth_tokens WHERE token_hash = ?",
        (token_hash,)
    ).fetchone()
    if session is None:
        return None, (jsonify({"error": "Invalid login token."}), 401)
    if datetime.fromisoformat(session["expires_at"]) <= datetime.now(timezone.utc):
        return None, (jsonify({"error": "Login token has expired."}), 401)
    administrator = connection.execute(
        "SELECT id, role, is_active FROM users WHERE id = ?",
        (session["user_id"],)
    ).fetchone()
    if administrator is None or not administrator["is_active"] or administrator["role"] != "administrator":
        return None, (jsonify({"error": "Administrator privileges are required."}), 403)
    return administrator, None


@app.get("/admin/users")
def admin_list_users():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        _, error = _require_administrator(connection)
        if error:
            return error
        users = connection.execute(
            "SELECT id, name, email, role, is_active FROM users ORDER BY id"
        ).fetchall()
        return jsonify({"users": [dict(user) for user in users]}), 200
    finally:
        connection.close()


@app.post("/admin/users")
def admin_create_user():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object."}), 400
    name, email, password = data.get("name"), data.get("email"), data.get("password")
    role = data.get("role", "reporter")
    if not all(isinstance(value, str) for value in (name, email, password, role)):
        return jsonify({"error": "Name, email, password, and role must be text."}), 400
    name, email, role = name.strip(), email.strip().lower(), role.strip().lower()
    if not name or "@" not in email or len(password) < 8:
        return jsonify({"error": "Enter a name, valid email, and password of at least 8 characters."}), 400
    if role not in SUPPORTED_USER_ROLES:
        return jsonify({"error": "Unsupported user role."}), 400
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        _, error = _require_administrator(connection)
        if error:
            return error
        cursor = connection.execute(
            "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
            (name, email, hash_password(password), role)
        )
        connection.commit()
        return jsonify({"id": cursor.lastrowid, "name": name, "email": email, "role": role, "is_active": True}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "That email is already registered."}), 409
    finally:
        connection.close()


@app.patch("/admin/users/<int:user_id>")
def admin_update_user(user_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Send a non-empty JSON object."}), 400
    allowed = {"name", "email", "role", "is_active"}
    if set(data) - allowed:
        return jsonify({"error": "Only name, email, role, and is_active can be updated."}), 400
    updates, values = [], []
    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return jsonify({"error": "Name must be non-empty text."}), 400
        updates.append("name = ?"); values.append(data["name"].strip())
    if "email" in data:
        if not isinstance(data["email"], str) or "@" not in data["email"].strip():
            return jsonify({"error": "A valid email is required."}), 400
        updates.append("email = ?"); values.append(data["email"].strip().lower())
    if "role" in data:
        if not isinstance(data["role"], str) or data["role"].strip().lower() not in SUPPORTED_USER_ROLES:
            return jsonify({"error": "Unsupported user role."}), 400
        updates.append("role = ?"); values.append(data["role"].strip().lower())
    if "is_active" in data:
        if not isinstance(data["is_active"], bool):
            return jsonify({"error": "is_active must be a boolean."}), 400
        updates.append("is_active = ?"); values.append(1 if data["is_active"] else 0)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        administrator, error = _require_administrator(connection)
        if error:
            return error
        target = connection.execute("SELECT id, role, is_active FROM users WHERE id = ?", (user_id,)).fetchone()
        if target is None:
            return jsonify({"error": "User not found."}), 404
        if user_id == administrator["id"] and (data.get("is_active") is False or data.get("role", "administrator") != "administrator"):
            return jsonify({"error": "You cannot deactivate or demote your own administrator account."}), 400
        if target["role"] == "administrator" and target["is_active"] and (data.get("is_active") is False or data.get("role", "administrator") != "administrator"):
            remaining = connection.execute(
                "SELECT COUNT(*) FROM users WHERE role = 'administrator' AND is_active = 1 AND id != ?",
                (user_id,)
            ).fetchone()[0]
            if remaining == 0:
                return jsonify({"error": "At least one active administrator must remain."}), 400
        values.append(user_id)
        connection.execute("UPDATE users SET " + ", ".join(updates) + " WHERE id = ?", values)
        if data.get("is_active") is False:
            connection.execute("DELETE FROM auth_tokens WHERE user_id = ?", (user_id,))
        connection.commit()
        updated = connection.execute(
            "SELECT id, name, email, role, is_active FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        return jsonify(dict(updated)), 200
    except sqlite3.IntegrityError:
        return jsonify({"error": "That email is already registered."}), 409
    finally:
        connection.close()
if __name__ == "__main__":
    initialize_database()
    app.run(debug=True, port=5001)
