# UR07 – Create a Project Implementation

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 1

**User story:** UR07 – Create a Project

**Source file:** Shared project `main.py`

## Implementation Overview

The application allows authenticated users to create projects for organising software bug reports.

The implementation:

1. Validates the project name and description.
2. Rejects invalid input and empty project names.
3. Verifies the user's access token.
4. Stores project information in the SQLite database.
5. Automatically adds the project creator as a member.
6. Rejects duplicate project names.
7. Returns status code 201 for successful creation.

## Implementation Code

```python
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
        return jsonify({
            "error": "A project with that name already exists."
        }), 409

    finally:
        connection.close()
```

## Verification

Relevant test methods:

- `test_project_creation_requires_login`
- `test_duplicate_project_name_is_rejected`
- `test_project_creation_rejects_invalid_inputs`

## Result

## Result

The implementation supports authenticated project creation with appropriate input validation.

- Successful project creation returns HTTP status code 201.
- The project creator automatically becomes a project member.
- Invalid project information is rejected.
- Duplicate project names are rejected with HTTP status code 409.

**Implementation verification:** Successful through source code inspection.

**Relevant test cases:** 3.


