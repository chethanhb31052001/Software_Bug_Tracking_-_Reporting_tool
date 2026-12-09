
# UR06 – Protect Account Passwords

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a registered user, I want my password to be stored securely so that my account credentials are protected.

## 2. Objective

The objective of UR06 is to protect user passwords by storing salted password hashes rather than plain-text passwords and verifying submitted passwords against their stored hashes.

## 3. Implementation Details

**Implementation file:** `sprint2/chethan/implementation/password_security.py`

The module contains two functions:

- `hash_password(password)`
- `verify_password(password, stored_hash)`

### 3.1 Password Hashing

The `hash_password()` function:

1. Generates a random 16-byte salt using `os.urandom(16)`.
2. Encodes the password using UTF-8.
3. Derives a password hash using PBKDF2-HMAC-SHA256.
4. Uses 200,000 iterations.
5. Converts the salt and derived hash into hexadecimal strings.
6. Returns them together in the format `salt_hex$hash_hex`.

### 3.2 Password Verification

The `verify_password()` function:

1. Splits the stored value into the salt and expected hash.
2. Converts the salt from hexadecimal into bytes.
3. Derives a hash from the submitted password using the same algorithm and iteration count.
4. Compares the calculated hash with the stored hash using `hmac.compare_digest()`.
5. Returns `True` when the hashes match and `False` when they do not.
6. Returns `False` if the stored hash has an invalid format.

## 4. Technical Details

| Parameter | Implementation |
|---|---|
| Hashing algorithm | PBKDF2-HMAC-SHA256 |
| Salt generation | `os.urandom(16)` |
| Salt length | 16 bytes |
| Iteration count | 200,000 |
| Password encoding | UTF-8 |
| Stored format | `salt_hex$hash_hex` |
| Hash comparison | `hmac.compare_digest()` |

## 5. Individual Test Cases

The following tests are implemented in `sprint2/chethan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_password_is_stored_as_hash_not_plain_text` | Checks that the password is not stored as plain text and that the correct password can be verified. |
| `test_password_verification_rejects_wrong_password` | Checks that an incorrect password fails verification. |
| `test_each_password_receives_a_unique_salt` | Checks that separate hashing operations generate different salts. |

### 5.1 Test Results

All three individual UR06 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Shared Application Test Evidence

The shared Flask application includes password hashing and password verification functionality.

Relevant tests in `test_main.py` include:

- `test_user_can_log_in_with_correct_password`
- `test_login_rejects_wrong_password`
- `test_password_is_stored_as_hash_not_plain_text`

The shared application test suite completed with 50 passed tests, 0 failures and 0 errors on 4 December 2026.

## 7. Conclusion

UR06 implements salted password hashing using PBKDF2-HMAC-SHA256 with 200,000 iterations and a random 16-byte salt. Password verification uses `hmac.compare_digest()` to compare the calculated and stored hashes.

All three individual UR06 unit tests passed.
