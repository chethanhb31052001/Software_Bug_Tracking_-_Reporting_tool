# UR12 – List Project Members Implementation

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 1

**User story:** UR12 – List Project Members

**Source file inspected:** Shared project `main.py`

## Implementation Overview

The application allows authorised project members to retrieve information about users associated with their project.

The implementation:

1. Retrieves and validates the user's access token.
2. Checks whether the access token has expired.
3. Verifies that the requested project exists.
4. Checks whether the requesting user belongs to the project.
5. Rejects unauthorised requests from non-members.
6. Retrieves project member IDs, names and email addresses.
7. Returns the membership list in JSON format.

## Implementation Code

```python
@app.get("/projects/<int:project_id>/members")
def list_project_members(project_id):
    authorization = request.headers.get("Authorization", "")

    if not authorization.startswith("Bearer "):
        return jsonify({
            "error": "Log in to view project members."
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
```

## Verification

The following relevant test method was identified:

- `test_creator_can_add_and_list_project_member`

## Result

**Implementation verification:** Successful.

**Relevant test cases:** 1.

The source code supports secure retrieval of project membership information and rejection of unauthorised non-member requests.

The shared project test suite was reported as passing with 50 tests, 0 failures and 0 errors.

Individual automated test execution has not been independently verified.
