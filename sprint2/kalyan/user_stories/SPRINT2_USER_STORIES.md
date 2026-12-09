# Sprint 2 – Assigned User Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. Introduction

This document records the four user stories assigned for my individual Sprint 2 work:

- UR23 – Prevent Duplicate Open Bug Reports
- UR24 – Change a Bug's Status
- UR25 – Record Status History
- UR26 – Assign a Bug to a Project Member

Each user story includes its description, acceptance criteria and corresponding implementation and test evidence.

## 2. UR23 – Prevent Duplicate Open Bug Reports

**User Story ID:** UR23
**Title:** Prevent Duplicate Open Bug Reports

**User Story:**

As a project member, I want the tool to identify duplicate open bug titles so that duplicate work is reduced.

### Acceptance Criteria

1. A duplicate open title in the same project is rejected and the existing bug ID is returned.
2. The comparison ignores letter case and surrounding spaces.
3. Resolved or closed bugs do not count as open duplicates.
4. The same title may be used in a different project.

**Implementation Evidence:**

`sprint2/kalyan/implementation/duplicate_detection.py`

**Test Evidence:**

- `test_duplicate_open_title_is_rejected`
- `test_duplicate_check_ignores_case_and_spaces`
- `test_resolved_bug_title_can_be_reused`
- `test_closed_bug_title_can_be_reused`
- `test_same_title_is_allowed_in_another_project`
- `test_no_duplicate_returns_none`
- `test_blank_or_non_text_title_is_not_a_duplicate`
- `test_invalid_bug_data_is_still_rejected`

## 3. UR24 – Change a Bug's Status

**User Story ID:** UR24
**Title:** Change a Bug's Status

**User Story:**

As a Developer, I want to change a bug's status so that the team can track its progress.

### Acceptance Criteria

1. Only the statuses `new`, `in_progress`, `resolved` and `closed` are accepted.
2. The bug's status is updated in the database.
3. Missing bugs return not found and non-members are rejected.

**Implementation Evidence:**

`sprint2/kalyan/implementation/bug_workflow.py`

**Test Evidence:**

- `test_member_can_change_bug_status`
- `test_unsupported_status_is_rejected`
- `test_non_dictionary_data_is_rejected`
- `test_missing_bug_returns_not_found`
- `test_non_member_cannot_change_status`

## 4. UR25 – Record Status History

**User Story ID:** UR25
**Title:** Record Status History

**User Story:**

As a Project Manager, I want status changes recorded so that the bug's progress can be reviewed.

### Acceptance Criteria

1. A genuine status change records the old status, new status and the user who made the change.
2. Submitting the same status does not add a duplicate history entry.
3. Every change is kept in the order it happened.

**Implementation Evidence:**

`sprint2/kalyan/implementation/bug_workflow.py`

**Test Evidence:**

- `test_status_change_is_recorded_in_history`
- `test_same_status_does_not_add_history`
- `test_history_keeps_every_change_in_order`

## 5. UR26 – Assign a Bug to a Project Member

**User Story ID:** UR26
**Title:** Assign a Bug to a Project Member

**User Story:**

As a Project Manager, I want to assign a bug to a project member so that responsibility is clear.

### Acceptance Criteria

1. A bug can be assigned to a member of the same project.
2. A user who is not a project member cannot be assigned.
3. The assignee ID must be a whole-number user ID.
4. Missing bugs return not found and non-members cannot assign bugs.

**Implementation Evidence:**

`sprint2/kalyan/implementation/bug_assignment.py`

**Test Evidence:**

- `test_bug_can_be_assigned_to_project_member`
- `test_non_member_cannot_be_assigned`
- `test_invalid_assignee_id_types_are_rejected`
- `test_non_dictionary_data_is_rejected`
- `test_missing_assignee_id_is_rejected`
- `test_missing_bug_returns_not_found`
- `test_non_member_cannot_assign_bug`

## 6. Sprint 2 Allocation and Test Summary

| Requirement | User story | Story points |
|---|---|---:|
| UR23 | Prevent duplicate open bug reports | 3 |
| UR24 | Change a bug's status | 3 |
| UR25 | Record status history | 3 |
| UR26 | Assign a bug to a project member | 3 |
| **Total** | **4 user stories** | **12** |

The four assigned user stories are covered by 23 individual unit tests.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR23 – Prevent Duplicate Open Bug Reports | 8 | 8 | 0 |
| UR24 – Change a Bug's Status | 5 | 5 | 0 |
| UR25 – Record Status History | 3 | 3 | 0 |
| UR26 – Assign a Bug to a Project Member | 7 | 7 | 0 |
| **Total** | **23** | **23** | **0** |

**Test execution date:** 9 December 2026
**Overall result:** PASS

## 7. Related Evidence

- Individual implementation: `sprint2/kalyan/implementation/`
- Individual test cases: `sprint2/kalyan/tests/SPRINT2_TEST_CASES.md`
- Individual test results: `sprint2/kalyan/results/SPRINT2_TEST_RESULTS.md`
- Recorded test output: `sprint2/kalyan/results/SPRINT2_PYTHON_TEST_RUN.txt`
- Individual contributions: `sprint2/kalyan/contributions/SPRINT2_CONTRIBUTIONS.md`
