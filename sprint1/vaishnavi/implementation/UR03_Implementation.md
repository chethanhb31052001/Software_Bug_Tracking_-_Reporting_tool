# UR03 – Sign Out Implementation

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 1

**User story:** UR03 – Sign Out

**Source file inspected:** Shared project `main.py`

## Implementation Overview

The application allows authenticated users to sign out securely by revoking their access tokens.

The implementation:

1. Retrieves the Bearer token from the request header.
2. Uses SHA-256 hashing to identify the stored token.
3. Removes the access token from the database.
4. Rejects missing and unknown access tokens.
5. Prevents further access using revoked tokens.
6. Returns a successful sign-out response.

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

The following relevant test methods were identified:

- `test_user_can_log_out`
- `test_password_and_logout_error_cases`

## Result

**Implementation verification:** Successful.

**Relevant test cases:** 2.

The source code supports successful logout, access token revocation and rejection of invalid logout requests.

The shared project test suite was reported as passing with 50 tests, 0 failures and 0 errors.

Individual automated test execution has not been independently verified.

