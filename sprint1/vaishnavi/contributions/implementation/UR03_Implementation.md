# UR03 – Sign Out Implementation

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 1

**User story:** UR03 – Sign Out

**Source file:** Shared project `main.py`

## Implementation Overview

The application allows authenticated users to sign out securely by revoking their access tokens.

The implementation:

1. Retrieves the Bearer token from the request header.
2. Generates a SHA-256 hash of the access token.
3. Removes the corresponding token from the database.
4. Rejects missing, unknown or revoked tokens.
5. Returns a successful sign-out response.

## Implementation Code

```python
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
```

## Verification

Relevant test methods:

- `test_user_can_log_out`
- `test_password_and_logout_error_cases`

## Result

The implementation supports authenticated project creation with appropriate input validation.

- Successful project creation returns HTTP status code 201.
- The project creator automatically becomes a project member.
- Invalid project information is rejected.
- Duplicate project names are rejected with HTTP status code 409.


**Relevant test cases:** 3.



