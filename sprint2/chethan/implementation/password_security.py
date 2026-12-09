import hashlib
import hmac
import os


def hash_password(password):
    """
    Generate a secure password hash using PBKDF2-HMAC-SHA256.

    A random 16-byte salt is generated for each password.
    The salt and password hash are stored as hexadecimal values
    separated by a '$' character.
    """
    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200_000
    )

    return f"{salt.hex()}${password_hash.hex()}"


def verify_password(password, stored_hash):
    """
    Verify a password against its stored salted hash.

    Returns True if the password matches, otherwise False.
    """
    try:
        salt_hex, expected_hash = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)

    except (ValueError, TypeError, AttributeError):
        return False

    actual_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200_000
    ).hex()

    return hmac.compare_digest(actual_hash, expected_hash)