# UR01 - Account Registration Implementation

**Module:** CO7095 Software Measurement and QA  
**User Story:** UR01 - Register an Account  
**Individual implementation file:** `registration.py`  
**Implementation location:** `sprint1/chethan/implementation/`  
**Verification date:** 9 December 2026

## 1. User Story and Requirement

UR01 requires a user to register an account by providing a name, email address and password.

The implementation validates the supplied details, prevents duplicate email addresses and securely stores the password hash in an SQLite database.

## 2. Individual Implementation

The individual implementation is provided in `registration.py` through the `Registration` class.

The `register()` method performs the following operations:

1. Checks that the name, email and password are text values.
2. Removes surrounding whitespace from the name and email.
3. Converts the email address to lowercase.
4. Rejects an empty name.
5. Checks that the email address contains `@`.
6. Requires a password of at least eight characters.
7. Hashes the password before database storage.
8. Inserts the account into the SQLite users table.
9. Returns status 201 when registration succeeds.
10. Returns status 409 when the email address already exists.
11. Returns status 400 when the supplied registration details are invalid.

## 3. Password Security

The implementation uses PBKDF2-HMAC-SHA256 for password hashing.

The password security implementation includes:

- A randomly generated 16-byte salt using `os.urandom(16)`.
- 200,000 PBKDF2 iterations.
- SHA-256 as the hashing algorithm.
- Storage of the salt and password hash in hexadecimal format, separated by `$`.
- Password verification using `hmac.compare_digest()`.

Plain-text passwords are not stored in the database.

## 4. Database Handling

The implementation creates an SQLite `users` table containing:

- `id`
- `name`
- `email`
- `password_hash`

The email column has a UNIQUE constraint to prevent duplicate accounts.

A parameterised SQL INSERT statement is used when storing account details. Database connections are closed in `finally` blocks.

The `get_user()` method retrieves a registered account using its email address.

## 5. Individual Test Verification

The individual implementation was tested using the command:

`python -m unittest sprint1.chethan.tests.test_sprint1 -v`

The following six tests cover UR01:

| Test method | Purpose |
|---|---|
| `test_valid_registration_creates_account` | Verifies successful account creation |
| `test_registration_rejects_invalid_details` | Verifies rejection of invalid registration details |
| `test_registration_rejects_non_text_fields` | Verifies rejection of non-text fields |
| `test_duplicate_email_is_rejected` | Verifies duplicate email prevention |
| `test_email_is_normalised` | Verifies email trimming and lowercase conversion |
| `test_password_is_stored_as_hash` | Verifies password hashing and verification |

**UR01 test result: 6 passed, 0 failed.**

## 6. Conclusion

The individual UR01 implementation provides account registration with input validation, duplicate email prevention, SQLite database storage and secure password hashing.

All six individual UR01 tests passed successfully.