# Sprint 2 – Test Execution Results

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. Introduction

This document records the testing evidence for the four user stories assigned during Sprint 2:

- UR23 – Prevent Duplicate Open Bug Reports
- UR24 – Change a Bug's Status
- UR25 – Record Status History
- UR26 – Assign a Bug to a Project Member

The results are recorded separately for the individual Python implementation modules and the shared Flask application.

## 2. Individual Unit Test Execution

**Test file:** `sprint2/kalyan/tests/test_sprint2.py`
**Test framework:** Python `unittest`
**Execution date:** 9 December 2026

**Command:**

`python -m unittest sprint2.kalyan.tests.test_sprint2 -v`

### 2.1 Results by User Story

| User story | Tests executed | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| UR23 – Prevent Duplicate Open Bug Reports | 8 | 8 | 0 | 0 |
| UR24 – Change a Bug's Status | 5 | 5 | 0 | 0 |
| UR25 – Record Status History | 3 | 3 | 0 | 0 |
| UR26 – Assign a Bug to a Project Member | 7 | 7 | 0 | 0 |
| **Total** | **23** | **23** | **0** | **0** |

**Execution time:** 0.005 seconds
**Overall result:** PASS

### 2.2 Individual Test Coverage

**UR23 – Prevent Duplicate Open Bug Reports**

- Submit the same title while the first bug is open.
- Submit the same title in capitals with spaces.
- Submit the title of a resolved bug.
- Submit the title of a closed bug.
- Submit the same title in a different project.
- Check a title that has no match.
- Check a blank, `None` and numeric title.
- Submit data that is not a dictionary.

**UR24 – Change a Bug's Status**

- Change status from `new` to `in_progress`.
- Send `waiting`, `IN_PROGRESS`, empty and `None`.
- Send status data that is not a dictionary.
- Change the status of a missing bug.
- Change status as a non-member.

**UR25 – Record Status History**

- Change status once and read the history.
- Send the same status twice.
- Change status three times.

**UR26 – Assign a Bug to a Project Member**

- Assign the bug to another project member.
- Assign the bug to a non-member.
- Send `True`, `"2"` and `2.5` as the assignee ID.
- Send assignment data that is not a dictionary.
- Send an empty request.
- Assign a bug that does not exist.
- Assign a bug as a non-member.

### 2.3 Execution Output

The recorded individual test execution output is saved in:

`sprint2/kalyan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 3. Shared Flask Application Test Execution

**Test file:** `test_main.py`
**Command:** `python -m unittest test_main -v`
**Execution date:** 9 December 2026

| Result | Count |
|---|---:|
| Total tests executed | 49 |
| Passed | 49 |
| Failed | 0 |
| Errors | 0 |

The relevant shared tests for my Sprint 2 stories are `test_duplicate_open_bug_title_is_rejected`, `test_status_change_is_recorded_in_history`, `test_status_update_rejects_unknown_status`, `test_status_update_returns_404_for_missing_bug`, `test_member_can_assign_and_view_assigned_bug` and `test_bug_assignment_rejects_non_member`.

The shared suite did not test that resolved/closed titles can be reused (UR23) or that repeating the same status adds no history row (UR25). Both are now covered by the individual tests `test_resolved_bug_title_can_be_reused`, `test_closed_bug_title_can_be_reused` and `test_same_status_does_not_add_history`.

These are two separate test executions. Their results are reported independently.

## 4. Conclusion

All 23 individual unit tests for UR23, UR24, UR25 and UR26 passed on 9 December 2026.
