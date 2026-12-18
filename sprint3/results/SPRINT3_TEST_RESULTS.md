# Sprint 3 Test Results — UR31, UR34 and UR40

## Automated test suite

Test module: `tests/test_sprint3_shashank.py`

Coverage includes:
- UR31: title search, description search, case-insensitive matching, literal `%` handling, and authentication.
- UR34: zero-count status/severity categories for an empty project and populated counts after a status change.
- UR40: authentication and administrator authorisation, account creation, role update, deactivation, blocked login for deactivated accounts, invalid roles, and last-administrator protection.

## Execution status in this workspace

Python syntax compilation passed for `src/bug_tracker/main.py` and `tests/test_sprint3_shashank.py` using `python -m py_compile`.

The runtime unit tests could not be executed in this workspace because Flask is not installed and package installation is unavailable (network access to the package index failed). Install the project dependency with `python -m pip install -r requirements.txt`, then run:

```bash
PYTHONPATH=src/bug_tracker python -m unittest tests.test_sprint3_shashank -v
```

Do not treat the acceptance tests as runtime-passed until that command has been run successfully in an environment with the declared dependency installed.
