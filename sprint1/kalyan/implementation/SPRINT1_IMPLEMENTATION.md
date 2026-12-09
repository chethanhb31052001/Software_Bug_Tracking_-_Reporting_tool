# Sprint 1 Individual Implementation - Kalyan

**Module:** CO7095 Software Measurement and QA
**Sprint:** Sprint 1 (2–23 November 2026)
**Assigned User Stories:** UR14, UR18, UR20, UR21 and UR22
**Implementation verification date:** 9 December 2026

## 1. Introduction

This document presents the individual implementation work for the five user stories assigned during Sprint 1:

- UR14 – Submit a Bug Report
- UR18 – Set Bug Severity
- UR20 – View Project Bugs
- UR21 – View a Bug Report
- UR22 – Edit a Bug Report

The implementation is organised into separate Python modules under `sprint1/kalyan/implementation/`. Each module contains the core logic for its assigned requirement and is tested with Python's built-in `unittest` framework.

The corresponding functions in the shared Flask application (`create_bug`, `list_project_bugs`, `get_bug`, `edit_bug`, `update_bug_status`, `assign_bug`) were also inspected to keep the behaviour consistent.

## 2. Implementation Structure

```text
sprint1/kalyan/implementation/
│
├── __init__.py
├── bug_reporting.py
├── bug_viewing.py
├── bug_editing.py
│
├── UR14_SUBMIT_BUG_REPORT.md
├── UR18_SET_BUG_SEVERITY.md
├── UR20_VIEW_PROJECT_BUGS.md
├── UR21_VIEW_BUG_REPORT.md
├── UR22_EDIT_BUG_REPORT.md
│
└── SPRINT1_IMPLEMENTATION.md
```

### 2.1 Module Responsibilities

| Python module | User story | Responsibility |
|---|---|---|
| bug_reporting.py | UR14, UR18 | Submitting bug reports and validating severity |
| bug_viewing.py | UR20, UR21 | Listing project bugs and viewing one bug |
| bug_editing.py | UR22, UR18 | Editing bug reports with validation |

All functions take a database connection and return a response dictionary together with an HTTP-style status code, in the same style as the other individual Sprint 2 modules in the repository.

## 3. UR14 – Submit a Bug Report

**Implementation file:** `bug_reporting.py`
**Main function:** `create_bug(connection, project_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary.
2. Checks that the title and description are text and not blank, and removes surrounding spaces.
3. Validates the severity (UR18) and priority against the supported values; severity defaults to `medium` and priority to `normal`.
4. Checks that `reproduction_steps`, `expected_result`, `actual_result` and `environment` are text, and trims them.
5. Checks that the user is a member of the project.
6. Inserts the bug with a parameterised SQL statement and commits the transaction.
7. Returns the new bug with status `new`.

| Condition | Response status |
|---|---:|
| Data is not a dictionary | 400 |
| Title or description blank or not text | 400 |
| Unsupported severity or priority | 400 |
| Optional field is not text | 400 |
| User is not a project member | 403 |
| Bug created | 201 |

**Verification:** 8 individual tests were executed and all passed.

## 4. UR18 – Set Bug Severity

**Implementation file:** `bug_reporting.py`
**Main function:** `validate_severity(severity)`

Severity is validated by `validate_severity()` in `bug_reporting.py`, which accepts only `low`, `medium`, `high` and `critical`. The same function is used by:

- `create_bug()` when a bug is submitted (default `medium` when no severity is given).
- `edit_bug()` in `bug_editing.py` when a bug is edited.

The comparison is exact, so values such as `HIGH`, an empty value or a number are rejected with status 400.

**Verification:** 5 individual tests were executed and all passed.

## 5. UR20 – View Project Bugs

**Implementation file:** `bug_viewing.py`
**Main function:** `list_project_bugs(connection, project_id, user_id)`

The function performs the following operations:

1. Checks that the user is a member of the project; otherwise returns 403.
2. Runs a parameterised query that selects only bugs with the requested `project_id`.
3. Orders the bugs by ID and returns them as a list of dictionaries.
4. Returns an empty list when the project has no bugs.

**Verification:** 4 individual tests were executed and all passed.

## 6. UR21 – View a Bug Report

**Implementation file:** `bug_viewing.py`
**Main function:** `get_bug(connection, project_id, bug_id, user_id)`

The function performs the following operations:

1. Checks that the user is a member of the project; otherwise returns 403.
2. Selects the bug using both the bug ID **and** the project ID, so a bug from another project cannot be read through this project.
3. Returns 404 when no matching bug exists.
4. Returns all bug fields, including reproduction steps, expected and actual results, environment, severity, priority and status.

**Verification:** 4 individual tests were executed and all passed.

## 7. UR22 – Edit a Bug Report

**Implementation file:** `bug_editing.py`
**Main function:** `edit_bug(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary.
2. Keeps only the supported fields: title, description, reproduction steps, expected result, actual result, environment, severity and priority.
3. Rejects requests that contain no supported field.
4. Checks that every value is text and trims it.
5. Rejects a blank title or description, an unsupported severity (UR18) or an unsupported priority.
6. Checks project membership (403) and that the bug exists in the project (404).
7. Builds a parameterised UPDATE statement, sets `updated_at` and commits.

| Condition | Response status |
|---|---:|
| Invalid data, no supported field, non-text value, blank title/description, invalid severity/priority | 400 |
| User is not a project member | 403 |
| Bug not found in the project | 404 |
| Bug updated | 200 |

**Verification:** 9 individual tests were executed and all passed.

## 8. Individual Unit Testing

**Test file:** `sprint1/kalyan/tests/test_sprint1.py`

**Command:**

```powershell
python -m unittest sprint1.kalyan.tests.test_sprint1 -v
```

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR14 – Submit a Bug Report | 8 | 8 | 0 |
| UR18 – Set Bug Severity | 5 | 5 | 0 |
| UR20 – View Project Bugs | 4 | 4 | 0 |
| UR21 – View a Bug Report | 4 | 4 | 0 |
| UR22 – Edit a Bug Report | 9 | 9 | 0 |
| **Total** | **30** | **30** | **0** |

- Total tests: 30
- Passed: 30
- Failed: 0
- Errors: 0
- Execution time: 0.005 seconds
- Overall result: PASS

The execution output is saved in `sprint1/kalyan/results/SPRINT1_PYTHON_TEST_RUN.txt`.

The tests use an in-memory SQLite database, so they run independently without changing the shared project's database.

## 9. Conclusion

The five assigned Sprint 1 user stories have individual Python implementation modules and executable unit tests. All 30 individual unit tests passed.
