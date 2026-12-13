# UR36 – Require Authentication for Protected Actions

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Sprint:** Sprint 3

**Story Points:** 4

**Assigned Issue:** #58

---

## 1. User Story

As a user, I want protected operations to require valid
authentication so that unauthorised access is prevented.

## 2. Implementation Objective

Implement access token validation to ensure that only
users with valid and unexpired tokens can pass
authentication checks.

## 3. Implementation Details

- Implemented access token creation and validation.
- Used SHA-256 hashing to protect stored tokens.
- Used SQLite to store authentication records.
- Implemented token expiration validation.
- Rejected missing authentication tokens.
- Rejected invalid authentication tokens.
- Rejected expired authentication tokens.
- Returned appropriate authentication response codes.

## 4. Technologies Used

- Python
- SQLite
- hashlib
- datetime
- Python unittest
- Visual Studio Code

## 5. Source Code Evidence

**Python Implementation:** UR36_Implementation.py

### Token Validation Logic

```python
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
```

## 6. Test Execution Results

| Test ID | Test Scenario | Expected | Actual | Result |
|---|---|---:|---:|---|
| UR36-TC01 | Valid token | 200 | 200 | PASS |
| UR36-TC02 | Missing token | 401 | 401 | PASS |
| UR36-TC03 | Invalid token | 401 | 401 | PASS |
| UR36-TC04 | Expired token | 401 | 401 | PASS |

### Testing Summary

- Total tests executed: 4
- Tests passed: 4
- Tests failed: 0
- Success rate: 100%
- Individual implementation status: PASSED

## 7. Execution Command

```bash
python implementation/UR36_Implementation.py
```

## 8. Execution Output

```text
UR36 - Authentication Testing
Valid token: (200, 'Authentication successful')
Missing token: (401, 'Authentication required')
Invalid token: (401, 'Invalid token')
Expired token: (401, 'Token expired')
```


## 10. Conclusion

The standalone UR36 implementation successfully
demonstrates access token validation.

All four individual automated tests passed successfully.

Integrated Flask endpoint verification remains necessary
to confirm authentication across protected operations.

