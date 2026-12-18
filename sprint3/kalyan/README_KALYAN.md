# README – Kalyan's Code, Tests and Evidence (Sprints 1 to 3)

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Related issue:** S3-17 Prepare and Verify Final README and Submission ZIP (#67) – group issue
**Purpose:** installation and run instructions for my part of the project, for the final README and submission ZIP. The commands below were tested from a freshly extracted ZIP of `main` (`ZIP_PACKAGE_CHECK.txt` in this folder).

## 1. What is included

| Sprint | User stories | Code | Tests | Evidence |
|---|---|---|---|---|
| 1 | UR14, UR18, UR20, UR21, UR22 | `sprint1/kalyan/implementation/` | `sprint1/kalyan/tests/` | `sprint1/kalyan/results/` |
| 2 | UR23, UR24, UR25, UR26 | `sprint2/kalyan/implementation/` | `sprint2/kalyan/tests/` | `sprint2/kalyan/results/`, `coverage/`, `evm/`, `cocomo/`, `team_testing/` |
| 3 | UR27, UR28, UR29, UR30 | `sprint3/kalyan/implementation/` | `sprint3/kalyan/tests/`, `sprint3/kalyan/integration/` | `sprint3/kalyan/results/`, `evm/`, `cocomo/`, `final_evidence/`, `report/` |

## 2. Requirements

| Requirement | Needed for | Notes |
|---|---|---|
| Python 3 (tested with 3.13) | Everything | My modules and tests use only the standard library (`sqlite3`, `unittest`, `random`, `ast`) |
| `coverage` (tested with 7.18) | Coverage measurement only | `pip install coverage` |
| `flask` (tested with 3.1) | The shared-app integration tests only | `pip install flask`; also needs the shared `main.py` (Section 5) |

No database setup is needed. Each test creates its own in-memory SQLite database.

## 3. Importing the project (university lab)

1. Extract the ZIP.
2. Open the extracted top-level folder (the one containing `sprint1`, `sprint2` and `sprint3`) as the project in PyCharm or VS Code, or `cd` into it in a terminal.
3. Run every command below **from that folder**. The tests use package imports such as `sprint1.kalyan.implementation`, so they do not work when run from inside a sub-folder.
4. On Windows, use `py` in place of `python` if `python` is not on the path.

## 4. Running my tests

```bash
# Sprint 1 – 30 tests
python -m unittest sprint1.kalyan.tests.test_sprint1

# Sprint 2 – 23 tests
python -m unittest sprint2.kalyan.tests.test_sprint2

# Sprint 3 – 60 tests (specification-based, random-based, white-box, concolic)
python -m unittest sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3

# Integration across my Sprint 1–3 modules – 7 tests
python -m unittest sprint3.kalyan.integration.test_integration_sprint1_to_3
```

Expected result: every command ends with `OK` (120 tests in total).

## 5. Shared application integration tests (UR27–UR30)

These tests call the shared Flask application in `src/bug_tracker/main.py`, which they find automatically (needs `flask`):

```bash
# UR27-UR30 through the shared app - 13 tests
python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30

# Shared application tests, including the defect regression tests - 56 tests
python -m unittest discover -s tests -t .

# Sprint 2 team acceptance tests (all Sprint 1-2 requirements) - 60 tests
python -m unittest sprint2.kalyan.team_testing.test_team_acceptance
```

Expected result: `OK` for each. To test another copy of `main.py`, set `BUG_TRACKER_APP_DIR` to its folder for the first command.

## 6. Coverage

```bash
python -m coverage run --branch --source=sprint1/kalyan/implementation,sprint2/kalyan/implementation,sprint3/kalyan/implementation -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3 sprint3.kalyan.integration.test_integration_sprint1_to_3
python -m coverage report -m
```

Expected result: `TOTAL 184 0 96 0 100%`.

## 7. Tools

```bash
# Concolic exploration of the Sprint 3 functions (prints each path; ends with 16 paths)
python -m sprint3.kalyan.tests.concolic_sprint3

# Replay the 16 generated inputs (used for the coverage-by-technique figures)
python -m sprint3.kalyan.tests.concolic_sprint3 --replay

# SLOC measurement for COCOMO II (measures src/bug_tracker/main.py and all implementation modules)
python sprint3/kalyan/cocomo/measure_size.py
```

## 8. ZIP check (my part)

A ZIP built from `main` (commit `01868b7`) was tested on 14 December 2026:

- 1.04 MB, 208 files, well under the 50 MB limit, with no integrity errors;
- extracted cleanly; all 82 of my files are present;
- every command in Sections 4–7 gave the expected result from the extracted folder.

Full output: `ZIP_PACKAGE_CHECK.txt`. That check was made before `main.py` was committed, so the shared-app tests were run with a separate copy of `main.py`. The shared application and its tests are now in `src/bug_tracker/` and `tests/`, and all of them pass from the repository (`integration/DEFECT_FIX_REGRESSION_RUN.txt`).
