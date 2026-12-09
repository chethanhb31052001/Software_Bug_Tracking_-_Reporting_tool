# Sprint 1 - Individual Implementation Summary

**Contributor:** Chethan  
**Module:** CO7095 Software Measurement and QA  
**Sprint:** Sprint 1 (2-23 November 2026)  
**Evidence verification date:** 9 December 2026

## 1. Implementation Overview

This document summarises the individual Python implementations completed for the three assigned Sprint 1 user stories:

- UR01 - Register an account
- UR04 - View my profile
- UR05 - Update my profile name

The implementations use Python and SQLite. They are organised into two implementation modules.

| User Story | Implementation file | Main class or method |
|---|---|---|
| UR01 - Register an Account | `registration.py` | `Registration.register()` |
| UR04 - View My Profile | `profile_management.py` | `ProfileManagement.view_profile()` |
| UR05 - Update My Profile Name | `profile_management.py` | `ProfileManagement.update_profile()` |

## 2. UR01 - Account Registration

**Source file:** `registration.py`  
**Class:** `Registration`

The registration implementation provides the following functionality:

- Initialises the SQLite `users` table when required.
- Validates that the name, email and password are text values.
- Removes surrounding whitespace from the name and email.
- Converts email addresses to lowercase.
- Checks that the name is not empty, the email contains `@`, and the password has at least eight characters.
- Hashes passwords using PBKDF2-HMAC-SHA256 with 200,000 iterations and a randomly generated 16-byte salt.
- Stores the salt and password hash in the `salt$hash` format.
- Provides password verification using `hmac.compare_digest()`.
- Uses parameterised SQL statements for database operations.
- Returns application status 201 for successful registration, 400 for invalid input and 409 for duplicate email addresses.

## 3. UR04 - View My Profile

**Source file:** `profile_management.py`  
**Class and method:** `ProfileManagement.view_profile()`

The profile retrieval implementation provides the following functionality:

- Accepts a Bearer token through the authorization value.
- Hashes the supplied token using SHA-256 before looking it up in the `auth_tokens` table.
- Checks whether the token exists and whether its expiry time is still valid.
- Rejects missing, invalid and expired tokens with application status 401.
- Retrieves the authenticated user's profile using the user ID associated with the validated token.
- Returns the user's ID, name, email and role when the profile is found.
- Returns application status 200 for successful retrieval and 404 when the associated user account cannot be found.

## 4. UR05 - Update My Profile Name

**Source file:** `profile_management.py`  
**Class and method:** `ProfileManagement.update_profile()`

The profile update implementation provides the following functionality:

- Checks that the supplied profile data is a dictionary.
- Validates that the name is a non-empty text value.
- Authenticates the user through the Bearer token validation method.
- Removes surrounding whitespace from the updated name.
- Uses the authenticated user's ID to identify the account being updated.
- Updates the user's name using a parameterised SQL statement.
- Commits the database transaction.
- Returns application status 200 after a successful update, 400 for invalid profile data and 401 for authentication failures.

## 5. Database and Implementation Practices

The individual implementation modules use SQLite for persistent account and profile data.

The implementation includes:

- Parameterised SQL statements for database queries and updates.
- Password hashing with a random salt.
- Password verification using a constant-time comparison function.
- SHA-256 hashing for stored authentication tokens.
- Authentication token expiry validation.
- Database connection closure using `finally` blocks.

## 6. Individual Implementation Files

| File | Description |
|---|---|
| `registration.py` | Individual UR01 account registration implementation |
| `profile_management.py` | Individual UR04 profile retrieval and UR05 profile update implementation |
| `UR01_REGISTRATION.md` | Detailed UR01 implementation evidence |
| `UR04_VIEW_PROFILE.md` | Detailed UR04 implementation evidence |
| `UR05_UPDATE_PROFILE.md` | Detailed UR05 implementation evidence |

## 7. Individual Testing

The individual implementations are covered by the test suite:

`tests/test_sprint1.py`

The test suite contains 15 tests across the three assigned user stories:

- UR01: 6 tests
- UR04: 4 tests
- UR05: 5 tests

The recorded individual test execution on 9 December 2026 completed with 15 passed, 0 failed and 0 errors.

Detailed test cases and execution results are documented separately in:

- `../tests/SPRINT1_TEST_CASES.md`
- `../results/SPRINT1_TEST_RESULTS.md`
- `../results/SPRINT1_PYTHON_TEST_RUN.txt`

## 8. Conclusion

The individual Sprint 1 implementation covers account registration, authenticated profile retrieval and authenticated profile name updates for UR01, UR04 and UR05. The implementation modules and their corresponding test evidence are maintained in this directory structure.
