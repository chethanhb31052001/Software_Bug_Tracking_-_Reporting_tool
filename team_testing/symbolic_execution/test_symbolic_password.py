import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "src" / "bug_tracker"))

import main


def malformed_hash_returns_false(password: str, stored_hash: str) -> bool:
    """
    pre: "$" not in stored_hash
    post: _ is False
    """
    return main.verify_password(password, stored_hash)


def hash_without_valid_hex_returns_false(password: str, stored_hash: str) -> bool:
    """
    pre: stored_hash.count("$") == 1
    pre: len(stored_hash.split("$")[0]) % 2 == 1
    post: _ is False
    """
    return main.verify_password(password, stored_hash)