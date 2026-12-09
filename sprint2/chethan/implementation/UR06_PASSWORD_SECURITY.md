# UR06 – Password Security Implementation

**Module:** CO7095 Software Measurement and QA
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**User Story:** UR06 – Protect Account Passwords
**Individual implementation file:** `password_security.py`
**Individual verification date:** 9 December 2026
**Shared application inspection date:** 4 December 2026

## 1. Requirement Overview

UR06 requires the application to protect user account passwords by storing secure password hashes instead of plaintext passwords.

The system must also verify submitted passwords during authentication, allowing users with correct credentials to log in while rejecting incorrect passwords.

## 2. Implementation Files

The individual implementation is contained in:

`sprint2/chethan/implementation/password_security.py`

The module provides two functions:

- `hash_password(password)`
- `verify_password(password, stored_hash)`

The corresponding password-security functionality was also inspected in the shared application `main.py`.

## 3. Password Hashing

### 3.1 Hashing Algorithm

The implementation uses PBKDF2-HMAC-SHA256 to derive a password hash.

The following parameters are used:

| Parameter | Implementation |
|---|---|
| Hashing algorithm | PBKDF2-HMAC-SHA256 |
| Salt generation | `os.urandom(16)` |
| Salt length | 16 bytes |
| Iteration count | 200,000 |
| Password encoding | UTF-8 |
| Salt representation | Hexadecimal |
| Hash representation | Hexadecimal |

### 3.2 Hashing Process

The `hash_password(password)` function performs these operations:

1. Generates a random 16-byte salt.
2. Encodes the supplied password using UTF-8.
3. Derives a password hash using `hashlib.pbkdf2_hmac()`.
4. Uses SHA-256 with 200,000 iterations.
5. Converts the salt and derived hash into hexadecimal strings.
6. Returns the salt and hash separated by a `$` character.

The stored value follows this structure:

```text
salt_hex$password_hash_hex
```

The original plaintext password is not returned or stored by this function.

### 3.3 Individual Implementation

The implementation uses:

```python
salt = os.urandom(16)

password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    salt,
    200_000
)

return f"{salt.hex()}${password_hash.hex()}"
```

A new random salt is generated each time the function hashes a password. Consequently, hashing the same password on separate occasions produces different stored values.

## 4. Password Verification

The `verify_password(password, stored_hash)` function checks whether a submitted password matches the stored password hash.

The verification process:

1. Splits the stored value into its salt and expected hash.
2. Converts the stored hexadecimal salt into bytes.
3. Derives a new hash from the submitted password using PBKDF2-HMAC-SHA256.
4. Uses the same 200,000 iteration count.
5. Compares the calculated hash with the stored hash using `hmac.compare_digest()`.

The function returns:

- `True` when the calculated hash matches the stored hash.
- `False` when the password does not match or the stored hash format is invalid.

Using `hmac.compare_digest()` provides a timing-resistant comparison for the hash values.

## 5. Shared Application Functionality

The corresponding password-security functionality was inspected in the shared project `main.py`.

The shared application uses the same password-hashing approach:

- PBKDF2-HMAC-SHA256.
- Random 16-byte salt.
- 200,000 iterations.
- Salt and hash stored in hexadecimal format.
- Password verification using `hmac.compare_digest()`.

The shared application uses these functions as part of its account registration and login functionality.

## 6. Individual Unit Testing

The individual tests are located in:

`sprint2/chethan/tests/test_sprint2.py`

The following tests verify the password-security module:

| Test method | Purpose |
|---|---|
| `test_password_is_stored_as_hash_not_plain_text` | Checks that the stored value is not the plaintext password and verifies the correct password. |
| `test_password_verification_rejects_wrong_password` | Checks that an incorrect password is rejected. |
| `test_each_password_receives_a_unique_salt` | Checks that separate hashing operations generate different stored values for the same password. |

### 6.1 Test Execution

Command:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

### 6.2 Results

All three UR06 individual unit tests passed.

| Result | Count |
|---|---:|
| Tests executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Errors | 0 |

The complete individual Sprint 2 test execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 7. Conclusion

The UR06 implementation provides password hashing and verification using PBKDF2-HMAC-SHA256, random salt generation and secure hash comparison.

The individual module implements the password-security functionality and is supported by three passing unit tests.

The implementation and verification evidence are maintained under the Chethan Sprint 2 directory.
