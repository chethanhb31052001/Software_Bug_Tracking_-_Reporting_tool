
# UR10 – Update a Project

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a project creator, I want to update my project's name or description so that its information remains accurate.

## 2. Objective

The objective of UR10 is to allow a project creator to update project information while preventing unauthorised users from modifying projects they do not own.

## 3. Implementation Details

**Implementation file:** `sprint2/chethan/implementation/project_management.py`

The module implements the function:

`update_project(connection, project_id, user_id, data)`

The function performs the following operations:

1. Checks that the supplied update data is a dictionary.
2. Validates the project name when provided.
3. Rejects a blank project name.
4. Validates that the project description is text when provided.
5. Rejects a request that contains no fields to update.
6. Checks whether the specified project exists.
7. Checks whether the supplied user ID matches the project's creator ID.
8. Builds an SQL update statement using parameterized values.
9. Commits the update when successful.
10. Rolls back the transaction if a duplicate project name causes an SQLite integrity error.

## 4. Validation and Response Handling

| Condition | Response status |
|---|---:|
| Invalid request data | 400 |
| Blank project name | 400 |
| Invalid description type | 400 |
| No fields supplied for update | 400 |
| Project does not exist | 404 |
| User is not the project creator | 403 |
| Duplicate project name | 409 |
| Successful update | 200 |

The function returns a response dictionary together with the corresponding HTTP status code.

## 5. Shared Application Integration

The shared Flask application provides the `PATCH /projects/<project_id>` endpoint.

The shared route handles Bearer-token authentication and token validation before processing the update request. It also checks project existence and creator permissions, validates the supplied fields, and handles the database update.

The individual `project_management.py` module contains the project update business logic, while the shared Flask route handles HTTP request processing and authentication.

## 6. Individual Test Cases

The following tests are implemented in `sprint2/chethan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_creator_can_update_project_name_and_description` | Checks that the project creator can update project information. |
| `test_non_creator_cannot_update_project` | Checks that a non-creator cannot update the project. |
| `test_duplicate_project_name_is_rejected` | Checks that duplicate project names are rejected. |
| `test_blank_project_name_is_rejected` | Checks that blank project names are rejected. |
| `test_invalid_description_type_is_rejected` | Checks that invalid description data types are rejected. |
| `test_empty_update_is_rejected` | Checks that an update request without fields is rejected. |
| `test_nonexistent_project_is_rejected` | Checks that updates to nonexistent projects are rejected. |

### 6.1 Test Results

All seven individual UR10 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 7 |
| Passed | 7 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 7. Shared Application Test Evidence

The relevant shared application tests are:

- `test_creator_can_update_project_name_and_description`
- `test_project_update_rejects_duplicate_name`
- `test_project_update_validation_cases`

The shared Flask application test suite completed with 50 passed tests, 0 failures and 0 errors on 4 December 2026.

## 8. Conclusion

UR10 provides project update functionality with input validation, project existence checks, creator authorisation and duplicate-name handling.

All seven individual UR10 unit tests passed, covering successful updates and the main validation and permission scenarios.
