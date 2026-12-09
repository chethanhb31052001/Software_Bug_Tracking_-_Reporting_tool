# UR05 - Update My Profile Name Implementation

**Module:** CO7095 Software Measurement and QA  
**User Story:** UR05 - Update My Profile Name  
**Individual implementation file:** `profile_management.py`  
**Implementation location:** `sprint1/chethan/implementation/`  
**Method:** `update_profile()`  
**Verification date:** 9 December 2026

## 1. User Story and Requirement

UR05 requires an authenticated user to update their own profile name.

The implementation validates the submitted profile data, authenticates the user and updates the name associated with their authenticated account.

## 2. Individual Implementation

The individual implementation is provided through the `ProfileManagement` class in `profile_management.py`.

The `update_profile()` method performs the following operations:

1. Checks that the submitted data is a Python dictionary.
2. Retrieves the name value from the submitted data.
3. Checks that the name is a string.
4. Rejects empty or whitespace-only names.
5. Validates the user's Bearer authentication token.
6. Hashes the token using SHA-256 through `_authenticate()`.
7. Checks whether the corresponding authentication session exists.
8. Checks whether the authentication token has expired.
9. Retrieves the authenticated user's ID.
10. Removes leading and trailing whitespace from the name.
11. Updates the name in the `users` table using the authenticated user's ID.
12. Commits the database transaction.
13. Returns the updated profile information with status 200.

## 3. Input Validation and Authentication

The implementation includes:

- Validation that submitted profile data is a dictionary.
- Validation that the name is a string.
- Rejection of blank or whitespace-only names.
- Removal of leading and trailing whitespace.
- Bearer token authentication.
- SHA-256 hashing of the supplied token.
- Authentication session expiry checking.

The update uses the authenticated user's ID. The user ID is not taken from the submitted profile data.

## 4. Database Handling

The implementation uses the `users` and `auth_tokens` tables.

The profile name is updated using a parameterised SQL statement:

`UPDATE users SET name = ? WHERE id = ?`

The database transaction is committed after the update.

Database connections are closed using `finally` blocks.

## 5. Response Handling

The `update_profile()` method returns the following status results:

| Condition | Status |
|---|---:|
| Valid data and authentication; profile name updated | 200 |
| Submitted data is not a dictionary | 400 |
| Name is missing, blank or not a string | 400 |
| Missing or invalid authentication token | 401 |
| Expired authentication token | 401 |

The method returns the response status and body in a Python dictionary.

## 6. Individual Test Verification

The individual implementation was tested using:

`python -m unittest sprint1.chethan.tests.test_sprint1 -v`

The following five tests cover UR05:

| Test method | Purpose |
|---|---|
| `test_authenticated_user_can_update_profile_name` | Verifies that an authenticated user can update their name |
| `test_profile_name_is_trimmed` | Verifies removal of leading and trailing whitespace |
| `test_blank_profile_name_is_rejected` | Verifies rejection of blank names |
| `test_non_text_profile_name_is_rejected` | Verifies rejection of non-text names |
| `test_non_json_profile_data_is_rejected` | Verifies rejection of data that is not a dictionary |

**UR05 test result: 5 passed, 0 failed.**

## 7. Conclusion

The individual UR05 implementation validates profile update data, authenticates the user, checks session expiry and updates the authenticated user's profile name in the database.

All five individual UR05 tests passed successfully.