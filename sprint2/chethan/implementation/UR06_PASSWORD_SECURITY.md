\# UR06 — Password Security Implementation



\*\*User story:\*\* UR06 — Protect account passwords  

\*\*Source file inspected:\*\* Shared project `main.py`  

\*\*Verification date:\*\* 4 December 2026



\## Implementation overview



The application protects account passwords by storing password hashes instead of plain-text passwords.



The implementation:



1\. Uses `hash\_password()` to process passwords before storage.

2\. Generates a random 16-byte salt.

3\. Uses PBKDF2-HMAC-SHA256 with 200,000 iterations.

4\. Stores the resulting password hash rather than the original password.

5\. Uses `verify\_password()` to check submitted passwords.

6\. Uses `hmac.compare\_digest()` for password-hash comparison.



\## Verification



The following test was executed individually:



\- `test\_password\_is\_stored\_as\_hash\_not\_plain\_text`



\*\*Result:\*\* Passed.



The full shared project test suite also passed with 50 tests, 0 failures and 0 errors.



\## Attribution note



This document describes the shared project implementation inspected for UR06 and records the test verification. It does not independently establish individual code authorship.

