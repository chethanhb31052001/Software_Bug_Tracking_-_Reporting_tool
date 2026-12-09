# Sprint 2 – Individual Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Test execution date:** 9 December 2026
**Test framework:** Python `unittest`

## 1. Introduction

This document describes the individual unit test cases prepared for the four assigned Sprint 2 user stories:

- UR23 – Prevent Duplicate Open Bug Reports
- UR24 – Change a Bug's Status
- UR25 – Record Status History
- UR26 – Assign a Bug to a Project Member

The tests are implemented in `sprint2/kalyan/tests/test_sprint2.py` and use Python's `unittest` framework with an in-memory SQLite database.

## 2. UR23 – Prevent Duplicate Open Bug Reports

**Implementation module:** `sprint2/kalyan/implementation/duplicate_detection.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR23-TC01 | `test_duplicate_open_title_is_rejected` | Submit the same title while the first bug is open. | Rejected; status 409 with the existing bug ID. |
| UR23-TC02 | `test_duplicate_check_ignores_case_and_spaces` | Submit the same title in capitals with spaces. | Rejected; status 409. |
| UR23-TC03 | `test_resolved_bug_title_can_be_reused` | Submit the title of a resolved bug. | Accepted; status 201. |
| UR23-TC04 | `test_closed_bug_title_can_be_reused` | Submit the title of a closed bug. | Accepted; status 201. |
| UR23-TC05 | `test_same_title_is_allowed_in_another_project` | Submit the same title in a different project. | Accepted; status 201. |
| UR23-TC06 | `test_no_duplicate_returns_none` | Check a title that has no match. | `None` returned. |
| UR23-TC07 | `test_blank_or_non_text_title_is_not_a_duplicate` | Check a blank, `None` and numeric title. | `None` returned. |
| UR23-TC08 | `test_invalid_bug_data_is_still_rejected` | Submit data that is not a dictionary. | Rejected by validation; status 400. |

## 3. UR24 – Change a Bug's Status

**Implementation module:** `sprint2/kalyan/implementation/bug_workflow.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR24-TC01 | `test_member_can_change_bug_status` | Change status from `new` to `in_progress`. | Status saved; status 200. |
| UR24-TC02 | `test_unsupported_status_is_rejected` | Send `waiting`, `IN_PROGRESS`, empty and `None`. | Each rejected; status 400. |
| UR24-TC03 | `test_non_dictionary_data_is_rejected` | Send status data that is not a dictionary. | Rejected; status 400. |
| UR24-TC04 | `test_missing_bug_returns_not_found` | Change the status of a missing bug. | Status 404. |
| UR24-TC05 | `test_non_member_cannot_change_status` | Change status as a non-member. | Rejected; status 403. |

## 4. UR25 – Record Status History

**Implementation module:** `sprint2/kalyan/implementation/bug_workflow.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR25-TC01 | `test_status_change_is_recorded_in_history` | Change status once and read the history. | One row: `new` → `in_progress`, changed by the member. |
| UR25-TC02 | `test_same_status_does_not_add_history` | Send the same status twice. | Status 200; still only one history row. |
| UR25-TC03 | `test_history_keeps_every_change_in_order` | Change status three times. | Three rows in the correct order. |

## 5. UR26 – Assign a Bug to a Project Member

**Implementation module:** `sprint2/kalyan/implementation/bug_assignment.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR26-TC01 | `test_bug_can_be_assigned_to_project_member` | Assign the bug to another project member. | Assignee saved; status 200. |
| UR26-TC02 | `test_non_member_cannot_be_assigned` | Assign the bug to a non-member. | Rejected; status 400; assignee unchanged. |
| UR26-TC03 | `test_invalid_assignee_id_types_are_rejected` | Send `True`, `"2"` and `2.5` as the assignee ID. | Each rejected; status 400. |
| UR26-TC04 | `test_non_dictionary_data_is_rejected` | Send assignment data that is not a dictionary. | Rejected; status 400. |
| UR26-TC05 | `test_missing_assignee_id_is_rejected` | Send an empty request. | Rejected; status 400. |
| UR26-TC06 | `test_missing_bug_returns_not_found` | Assign a bug that does not exist. | Status 404. |
| UR26-TC07 | `test_non_member_cannot_assign_bug` | Assign a bug as a non-member. | Rejected; status 403. |

## 6. Test Execution Summary

The individual test module was executed using:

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

**Execution date:** 9 December 2026
**Overall result:** PASS

## 7. Test Evidence

The individual test implementation is available in:

`sprint2/kalyan/tests/test_sprint2.py`

The recorded execution output is available in:

`sprint2/kalyan/results/SPRINT2_PYTHON_TEST_RUN.txt`
