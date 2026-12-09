# UR04 - View My Profile Implementation

**Module:** CO7095 Software Measurement and QA  
**User Story:** UR04 - View My Profile  
**Individual implementation file:** `profile_management.py`  
**Implementation location:** `sprint1/chethan/implementation/`  
**Method:** `view_profile()`  
**Verification date:** 9 December 2026

## 1. User Story and Requirement

UR04 requires an authenticated user to view their own profile details.

The implementation authenticates the user through a Bearer token and retrieves the profile associated with the authenticated account.

## 2. Individual Implementation

The individual implementation is provided through the `ProfileManagement` class in `profile_management.py`.

The `view_profile()` method performs the following operations:

1. Receives the Authorization header.
2. Requires the header to contain a Bearer token.
3. Extracts the supplied token.
4. Hashes the token using SHA-256.
5. Looks up the token hash in the `auth_tokens` table.
6. Rejects tokens that do not exist.
7. Checks whether the token has expired.
8. Retrieves the user ID associated with the authenticated session.
9. Retrieves the corresponding user profile from the `users` table.
10. Returns the profile details with status 200 when successful.

## 3. Authentication and Session Validation

The `_authenticate()` method handles authentication and session validation.

The implementation includes:

- Bearer token validation.
- SHA-256 token hashing.
- Parameterised SQL lookup of the token hash.
- Session expiry checking using `datetime`.
- UTC timezone-aware expiry comparison.

The original token is not stored in the authentication table. The database stores its SHA-256 hash.

## 4. Database Handling

The implementation creates an `auth_tokens` table containing:

- `id`
- `user_id`
- `token_hash`
- `expires_at`

The profile is retrieved from the `users` table using the authenticated user's ID.

The profile query returns:

- `id`
- `name`
- `email`
- `role`

Database connections are closed using `finally` blocks.

## 5. Response Handling

The `view_profile()` method returns the following status results:

| Condition | Status |
|---|---:|
| Valid authentication and profile found | 200 |
| Missing or invalid Bearer token | 401 |
| Expired authentication token | 401 |
| User account not found | 404 |

The method returns the response status and body in a Python dictionary.

## 6. Individual Test Verification

The individual implementation was tested using:

`python -m unittest sprint1.chethan.tests.test_sprint1 -v`

The following four tests cover UR04:

| Test method | Purpose |
|---|---|
| `test_authenticated_user_can_view_own_profile` | Verifies authenticated profile retrieval |
| `test_unauthenticated_user_cannot_view_profile` | Verifies rejection without authentication |
| `test_invalid_token_cannot_view_profile` | Verifies rejection of an invalid token |
| `test_expired_token_cannot_view_profile` | Verifies rejection of an expired token |

**UR04 test result: 4 passed, 0 failed.**

## 7. Conclusion

The individual UR04 implementation provides authenticated profile retrieval, token validation, session expiry checking and database-backed user profile access.

All four individual UR04 tests passed successfully.