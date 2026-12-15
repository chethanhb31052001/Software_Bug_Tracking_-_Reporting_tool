# Sprint 3 â€“ Individual Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 3 (15 December 2026 â€“ 3 January 2027)
**Test framework:** Python `unittest`

## 1. Introduction

This document records the individual testing activities for the three Sprint 3 user stories assigned to Chethan:

- UR13 â€“ Remove Project Member
- UR32 â€“ Filter Bugs by Status
- UR37 â€“ Restrict Project Data to Members

Testing covers three approaches:

1. Black-box specification-based testing.
2. Black-box random-based testing.
3. White-box testing.

Additional manual symbolic execution analysis and concolic-style concrete-input exploration are documented separately for each user story.

The tests use Python's built-in `unittest` framework and SQLite in-memory databases. They test the individual implementation modules independently of the shared application test suite.

## 2. UR13 â€“ Remove Project Member

**Implementation module:** `sprint3/chethan/implementation/project_member_management.py`

### 2.1 Specification-based tests

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR13-TC01 | `test_creator_can_remove_eligible_member` | Verify that the project creator can remove an eligible member. | Status 200; membership is deleted. |
| UR13-TC02 | `test_non_creator_cannot_remove_member` | Verify that a non-creator cannot remove another member. | Status 403; membership remains unchanged. |
| UR13-TC03 | `test_creator_cannot_remove_themselves` | Verify that the creator cannot remove themselves. | Status 400. |
| UR13-TC04 | `test_non_member_cannot_be_removed` | Verify that a user who is not a member cannot be removed. | Status 404. |
| UR13-TC05 | `test_member_with_open_assigned_bug_cannot_be_removed` | Verify that a member assigned an unresolved bug cannot be removed. | Status 409; membership remains unchanged. |
| UR13-TC06 | `test_member_with_only_resolved_bugs_can_be_removed` | Verify that a member with only resolved bugs can be removed. | Status 200. |
| UR13-TC07 | `test_nonexistent_project_cannot_have_member_removed` | Verify removal from a nonexistent project is rejected. | Status 404. |

### 2.2 Random-based tests

| Test method | Test objective |
|---|---|
| `test_random_eligible_members_can_be_removed` | Generate multiple eligible member-removal scenarios and verify successful removal. |
| `test_random_members_with_open_bugs_cannot_be_removed` | Generate multiple scenarios involving members with open assigned bugs and verify removal is rejected. |

The UR13 random tests exercise 40 generated scenarios: 20 eligible removal cases and 20 cases involving open assigned bugs.

### 2.3 White-box tests

| Test method | Test objective |
|---|---|
| `test_nonexistent_project_returns_404` | Exercise the missing-project branch. |
| `test_non_creator_requester_returns_403` | Exercise the requester-authorisation rejection branch. |
| `test_creator_cannot_remove_themselves` | Exercise the creator self-removal rejection branch. |
| `test_non_member_returns_404` | Exercise the target-membership rejection branch. |
| `test_member_with_open_bug_returns_409` | Exercise the open assigned-bug rejection branch. |
| `test_eligible_member_is_removed_successfully` | Exercise the successful removal path. |
| `test_resolved_bug_does_not_prevent_removal` | Verify the allowed resolved-bug condition. |
| `test_closed_bug_does_not_prevent_removal` | Verify the allowed closed-bug condition. |

## 3. UR32 â€“ Filter Bugs by Status

**Implementation module:** `sprint3/chethan/implementation/bug_status_filter.py`

### 3.1 Specification-based tests

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR32-TC01 | `test_valid_status_returns_matching_bugs` | Verify that a valid status returns matching bugs. | Status 200; matching records are returned. |
| UR32-TC02 | `test_filter_returns_only_selected_status` | Verify that returned bugs have only the requested status. | Status 200; every returned bug has the selected status. |
| UR32-TC03 | `test_invalid_status_is_rejected` | Verify that an unsupported status is rejected. | Status 400; error response is returned. |
| UR32-TC04 | `test_valid_status_with_no_matching_bugs_returns_empty_list` | Verify filtering when no bugs match a valid status. | Status 200; empty bug list is returned. |
| UR32-TC05 | `test_filter_returns_only_bugs_from_selected_project` | Verify that bugs from other projects are excluded. | Status 200; only selected-project bugs are returned. |

### 3.2 Random-based tests

| Test method | Test objective |
|---|---|
| `test_random_status_filter_matches_expected_records` | Generate bug records and verify filtering across multiple projects and valid status combinations. |
| `test_random_invalid_status_is_rejected` | Generate unsupported status inputs and verify rejection. |

The UR32 random tests exercise 20 project/status combinations across five projects and four valid statuses, together with five invalid status inputs.

### 3.3 White-box tests

| Test method | Test objective |
|---|---|
| `test_invalid_status_takes_rejection_branch` | Exercise the invalid-status rejection branch. |
| `test_query_excludes_bugs_from_other_projects` | Verify the project restriction in the database query. |
| `test_valid_status_takes_query_branch` | Exercise the valid-status query branch. |
| `test_valid_status_with_no_matching_rows` | Exercise the valid query path when no records match. |

## 4. UR37 â€“ Restrict Project Data to Members

**Implementation module:** `sprint3/chethan/implementation/project_access_control.py`

### 4.1 Specification-based tests

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR37-TC01 | `test_project_member_is_recognised` | Verify that an existing project member is recognised. | Returns `True`. |
| UR37-TC02 | `test_non_member_is_not_recognised` | Verify that a non-member is not recognised. | Returns `False`. |
| UR37-TC03 | `test_member_is_granted_project_access` | Verify that a project member is granted access. | Status 200; access-granted response. |
| UR37-TC04 | `test_non_member_is_denied_project_access` | Verify that a non-member is denied access. | Status 403; error response. |
| UR37-TC05 | `test_nonexistent_project_returns_not_found` | Verify access checks for a nonexistent project. | Status 404; project-not-found response. |
| UR37-TC06 | `test_membership_is_isolated_between_projects` | Verify that membership in one project does not grant access to another. | Membership is recognised only for the associated project. |
| UR37-TC07 | `test_creator_has_access_when_recorded_as_member` | Verify that a creator recorded as a member is granted access. | Status 200. |

### 4.2 Random-based tests

| Test method | Test objective |
|---|---|
| `test_random_members_receive_project_access` | Generate member scenarios and verify access is granted. |
| `test_random_non_members_are_denied_access` | Generate non-member scenarios and verify access is denied. |
| `test_random_nonexistent_projects_return_not_found` | Generate nonexistent-project scenarios and verify the 404 response. |

The UR37 random tests exercise 80 scenarios: 30 member-access cases, 30 non-member cases and 20 nonexistent-project cases.

### 4.3 White-box tests

| Test method | Test objective |
|---|---|
| `test_existing_member_returns_true` | Exercise the positive membership-check result. |
| `test_non_member_returns_false` | Exercise the negative membership-check result. |
| `test_member_of_another_project_is_not_member` | Verify membership isolation between projects. |
| `test_nonexistent_project_returns_404` | Exercise the missing-project branch. |
| `test_non_member_is_denied_access` | Exercise the access-denial branch. |
| `test_member_is_granted_access` | Exercise the successful access branch. |
| `test_creator_has_access_when_recorded_as_member` | Verify access for a creator recorded in the membership table. |

## 5. Test Execution Summary

The original specification-based test suite contains 19 test methods:

| User story | Test methods | Passed | Failed |
|---|---:|---:|---:|
| UR13 | 7 | 7 | 0 |
| UR32 | 5 | 5 | 0 |
| UR37 | 7 | 7 | 0 |
| **Total** | **19** | **19** | **0** |

The random-based test suites contain seven test methods:

| User story | Test methods | Passed | Failed |
|---|---:|---:|---:|
| UR13 | 2 | 2 | 0 |
| UR32 | 2 | 2 | 0 |
| UR37 | 3 | 3 | 0 |
| **Total** | **7** | **7** | **0** |

The white-box test suites contain 19 test methods:

| User story | Test methods | Passed | Failed |
|---|---:|---:|---:|
| UR13 | 8 | 8 | 0 |
| UR32 | 4 | 4 | 0 |
| UR37 | 7 | 7 | 0 |
| **Total** | **19** | **19** | **0** |

### Combined execution result

The combined execution included all three testing approaches.

| Testing approach | Test methods | Passed | Failed |
|---|---:|---:|---:|
| Specification-based | 19 | 19 | 0 |
| Random-based | 7 | 7 | 0 |
| White-box | 19 | 19 | 0 |
| **Total** | **45** | **45** | **0** |

**Verified combined result:** 45 passed, 0 failed and 0 errors.

The combined tests were executed using:

```powershell
python -m unittest `
sprint3.chethan.tests.test_sprint3 `
sprint3.chethan.tests.test_sprint3_random `
sprint3.chethan.tests.test_sprint3_random_ur13 `
sprint3.chethan.tests.test_sprint3_random_ur37 `
sprint3.chethan.tests.test_white_box_ur32 `
sprint3.chethan.tests.test_white_box_ur13 `
sprint3.chethan.tests.test_white_box_ur37 -v
