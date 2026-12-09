# Sprint 2 test execution — Shashank

- Scope: UR15 (reproduction steps), UR16 (expected and actual results), UR19 (bug priority).
- Command: `python -m unittest discover -s sprint2/shashank/tests -p "test_*.py" -v`
- Result: **11 tests passed; 0 failures; 0 errors.**
- Captured output: `SPRINT2_PYTHON_TEST_RUN.txt`.

These tests exercise the standalone, in-memory reference implementation in `implementation/bug_reporting.py`. UR19 checks Project Manager role authorisation and supported priority values. Confirm the priority vocabulary with the team and integrate with the shared application's database and authorisation layers before claiming end-to-end integration. Re-run the command from the repository root to reproduce the result.
