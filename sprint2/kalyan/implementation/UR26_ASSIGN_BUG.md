# UR26 – Assign a Bug to a Project Member

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a Project Manager, I want to assign a bug to a project member so that responsibility is clear.

## 2. Acceptance Criteria

- A bug can be assigned to a member of the same project.
- A user who is not a project member cannot be assigned.
- The assignee ID must be a whole-number user ID.
- Missing bugs return not found and non-members cannot assign bugs.

## 3. Implementation Details

**Implementation file:** `sprint2/kalyan/implementation/bug_assignment.py`

**Main function:** `assign_bug(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary and contains `assignee_id`.
2. Accepts only a whole-number user ID (booleans, text and decimals are rejected).
3. Checks that the requesting user is a project member (403).
4. Checks that the bug exists in the project (404).
5. Checks that the assignee is also a member of the same project (400 if not).
6. Saves the assignee with a parameterised UPDATE statement and commits.

Clearing an assignment (setting it to empty) is UR27, which is planned for Sprint 3, so it is not part of this function.

## 4. Shared Application Integration

The shared Flask application provides `PATCH /projects/<project_id>/bugs/<bug_id>/assignee` with the same membership checks for both the requester and the assignee.

## 5. Individual Test Cases

The following tests are implemented in `sprint2/kalyan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_bug_can_be_assigned_to_project_member` | Assign the bug to another project member. |
| `test_non_member_cannot_be_assigned` | Assign the bug to a non-member. |
| `test_invalid_assignee_id_types_are_rejected` | Send `True`, `"2"` and `2.5` as the assignee ID. |
| `test_non_dictionary_data_is_rejected` | Send assignment data that is not a dictionary. |
| `test_missing_assignee_id_is_rejected` | Send an empty request. |
| `test_missing_bug_returns_not_found` | Assign a bug that does not exist. |
| `test_non_member_cannot_assign_bug` | Assign a bug as a non-member. |

### 5.1 Test Results

All 7 individual UR26 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 7 |
| Passed | 7 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR26 assigns bugs only to members of the same project and rejects invalid assignee IDs. All 7 individual UR26 tests passed.
