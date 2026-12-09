# Sprint 2 Individual Implementation - Kalyan

**Module:** CO7095 Software Measurement and QA
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Assigned User Stories:** UR23, UR24, UR25 and UR26
**Implementation verification date:** 9 December 2026

## 1. Introduction

This document presents the individual implementation work for the four user stories assigned during Sprint 2:

- UR23 – Prevent Duplicate Open Bug Reports
- UR24 – Change a Bug's Status
- UR25 – Record Status History
- UR26 – Assign a Bug to a Project Member

The implementation is organised into separate Python modules under `sprint2/kalyan/implementation/`. Each module contains the core logic for its assigned requirement and is tested with Python's built-in `unittest` framework.

The corresponding functions in the shared Flask application (`create_bug`, `list_project_bugs`, `get_bug`, `edit_bug`, `update_bug_status`, `assign_bug`) were also inspected to keep the behaviour consistent.

## 2. Implementation Structure

```text
sprint2/kalyan/implementation/
│
├── __init__.py
├── duplicate_detection.py
├── bug_workflow.py
├── bug_assignment.py
│
├── UR23_PREVENT_DUPLICATE_BUGS.md
├── UR24_CHANGE_BUG_STATUS.md
├── UR25_RECORD_STATUS_HISTORY.md
├── UR26_ASSIGN_BUG.md
│
└── SPRINT2_IMPLEMENTATION.md
```

### 2.1 Module Responsibilities

| Python module | User story | Responsibility |
|---|---|---|
| duplicate_detection.py | UR23 | Detecting duplicate open bug titles |
| bug_workflow.py | UR24, UR25 | Changing bug status and recording status history |
| bug_assignment.py | UR26 | Assigning bugs to project members |

All functions take a database connection and return a response dictionary together with an HTTP-style status code, in the same style as the other individual Sprint 2 modules in the repository.

## 3. UR23 – Prevent Duplicate Open Bug Reports

**Implementation file:** `duplicate_detection.py`
**Main function:** `create_bug_without_duplicates(connection, project_id, user_id, data)`

The module provides two functions:

- `find_open_duplicate(connection, project_id, title)` searches the project for a bug with the same title, ignoring letter case and surrounding spaces, and ignoring bugs whose status is `resolved` or `closed`. It returns the existing bug ID or `None`.
- `create_bug_without_duplicates(connection, project_id, user_id, data)` calls `find_open_duplicate()` first. If a duplicate exists it returns status 409 with `duplicate_bug_id`; otherwise it submits the bug using the Sprint 1 `create_bug()` function (UR14), so all UR14 validation still applies.

**Verification:** 8 individual tests were executed and all passed.

## 4. UR24 – Change a Bug's Status

**Implementation file:** `bug_workflow.py`
**Main function:** `update_bug_status(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary.
2. Accepts only `new`, `in_progress`, `resolved` and `closed`.
3. Checks project membership (403) and that the bug exists in the project (404).
4. Updates the bug's status and `updated_at` with a parameterised statement.
5. Records the change in the history table (UR25) and commits.

| Condition | Response status |
|---|---:|
| Invalid data or unsupported status | 400 |
| User is not a project member | 403 |
| Bug not found in the project | 404 |
| Status updated | 200 |

**Verification:** 5 individual tests were executed and all passed.

## 5. UR25 – Record Status History

**Implementation file:** `bug_workflow.py`
**Main function:** `update_bug_status(...)` and `get_status_history(connection, bug_id)`

`update_bug_status()` reads the bug's current status before updating it. If the new status is different, it inserts a row into `bug_status_history` with the bug ID, the user who made the change, the old status and the new status. If the status is the same, no history row is added, and the response shows `history_recorded: false`.

`get_status_history(connection, bug_id)` returns all history rows for a bug in the order they were recorded.

**Verification:** 3 individual tests were executed and all passed.

## 6. UR26 – Assign a Bug to a Project Member

**Implementation file:** `bug_assignment.py`
**Main function:** `assign_bug(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary and contains `assignee_id`.
2. Accepts only a whole-number user ID (booleans, text and decimals are rejected).
3. Checks that the requesting user is a project member (403).
4. Checks that the bug exists in the project (404).
5. Checks that the assignee is also a member of the same project (400 if not).
6. Saves the assignee with a parameterised UPDATE statement and commits.

Clearing an assignment (setting it to empty) is UR27, which is planned for Sprint 3, so it is not part of this function.

**Verification:** 7 individual tests were executed and all passed.

## 7. Individual Unit Testing

**Test file:** `sprint2/kalyan/tests/test_sprint2.py`

**Command:**

```powershell
python -m unittest sprint2.kalyan.tests.test_sprint2 -v
```

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR23 – Prevent Duplicate Open Bug Reports | 8 | 8 | 0 |
| UR24 – Change a Bug's Status | 5 | 5 | 0 |
| UR25 – Record Status History | 3 | 3 | 0 |
| UR26 – Assign a Bug to a Project Member | 7 | 7 | 0 |
| **Total** | **23** | **23** | **0** |

- Total tests: 23
- Passed: 23
- Failed: 0
- Errors: 0
- Execution time: 0.005 seconds
- Overall result: PASS

The execution output is saved in `sprint2/kalyan/results/SPRINT2_PYTHON_TEST_RUN.txt`.

The tests use an in-memory SQLite database, so they run independently without changing the shared project's database.

## 8. Conclusion

The four assigned Sprint 2 user stories have individual Python implementation modules and executable unit tests. All 23 individual unit tests passed.
