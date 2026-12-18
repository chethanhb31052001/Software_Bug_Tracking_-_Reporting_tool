@'
# Sprint 3 Test Results — UR31, UR34 and UR40

## Automated test suite

**Test module:** `sprint3/shashank/tests/test_sprint3_shashank.py`

### Coverage

- **UR31:** Title search, description search, case-insensitive matching, literal `%` handling, and project membership authentication.
- **UR34:** Zero-count status/severity categories for an empty project and populated counts after a status change.
- **UR40:** Authentication and administrator authorisation, account creation, role update, deactivation, blocked login for deactivated accounts, invalid roles, and last-administrator protection.

## Runtime test execution

**Command executed:**

```bash
python -m unittest sprint3.shashank.tests.test_sprint3_shashank -v