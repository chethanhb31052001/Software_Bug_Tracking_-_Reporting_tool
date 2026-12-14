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

These 13 tests call the shared Flask `main.py`. `main.py` is not in the repository (`src/bug_tracker/main.py` is an empty file), so the tests are **skipped** unless you give the folder that contains `main.py`:

```bash
# macOS / Linux
BUG_TRACKER_APP_DIR=/path/to/folder/with/main.py python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30

# Windows (Command Prompt)
set BUG_TRACKER_APP_DIR=C:\path\to\folder\with\main.py
python -m unittest sprint3.kalyan.integration.test_shared_app_ur27_ur30
```

Expected result: `OK (expected failures=1)`. The expected failure is defect INT-01 in the shared `main.py` (`sprint3/kalyan/integration/INTEGRATION_AND_REGRESSION_TESTING.md`).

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

# SLOC measurement for COCOMO II (needs the path to the shared main.py)
python sprint3/kalyan/cocomo/measure_size.py path/to/main.py
```

## 8. ZIP check (my part)

A ZIP built from `main` (commit `01868b7`) was tested on 14 December 2026:

- 1.04 MB, 208 files, well under the 50 MB limit, with no integrity errors;
- extracted cleanly; all 82 of my files are present;
- every command in Sections 4–7 gave the expected result from the extracted folder.

Full output: `ZIP_PACKAGE_CHECK.txt`. Note for the team: the final ZIP has no runnable shared application until the real `main.py` (and its tests) are committed in place of the empty files in `src/bug_tracker/` and `tests/`.
