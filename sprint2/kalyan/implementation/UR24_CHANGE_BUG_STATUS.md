# UR24 – Change a Bug's Status

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a Developer, I want to change a bug's status so that the team can track its progress.

## 2. Acceptance Criteria

- Only the statuses `new`, `in_progress`, `resolved` and `closed` are accepted.
- The bug's status is updated in the database.
- Missing bugs return not found and non-members are rejected.

## 3. Implementation Details

**Implementation file:** `sprint2/kalyan/implementation/bug_workflow.py`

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

## 4. Shared Application Integration

The shared Flask application provides `PATCH /projects/<project_id>/bugs/<bug_id>/status`. The shared route handles Bearer-token authentication before the same status validation.

## 5. Individual Test Cases

The following tests are implemented in `sprint2/kalyan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_member_can_change_bug_status` | Change status from `new` to `in_progress`. |
| `test_unsupported_status_is_rejected` | Send `waiting`, `IN_PROGRESS`, empty and `None`. |
| `test_non_dictionary_data_is_rejected` | Send status data that is not a dictionary. |
| `test_missing_bug_returns_not_found` | Change the status of a missing bug. |
| `test_non_member_cannot_change_status` | Change status as a non-member. |

### 5.1 Test Results

All 5 individual UR24 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 5 |
| Passed | 5 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR24 updates a bug's status to supported values only, with membership and not-found checks. All 5 individual UR24 tests passed.
