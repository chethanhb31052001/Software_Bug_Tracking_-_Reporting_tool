# UR10 – Update a Project Implementation

**Module:** CO7095 Software Measurement and QA
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**User Story:** UR10 – Update a Project
**Shared application endpoint:** `PATCH /projects/<project_id>`
**Individual implementation file:** `project_management.py`
**Individual verification date:** 9 December 2026
**Shared application inspection date:** 4 December 2026

## 1. Requirement Overview

UR10 allows a project creator to update project information, including its name and description.

The application must validate submitted information, verify that the project exists and ensure that only the project creator can update it.

Invalid input and duplicate project names must be rejected without applying an unsuccessful update.

## 2. Implementation Files

The individual implementation is contained in:

`sprint2/chethan/implementation/project_management.py`

The module provides the function:

`update_project(connection, project_id, user_id, data)`

The corresponding functionality was inspected in the shared project `main.py`, where the `PATCH /projects/<project_id>` endpoint handles HTTP requests and authentication.

## 3. Function Parameters and Return Values

The `update_project()` function accepts:

| Parameter | Purpose |
|---|---|
| `connection` | Database connection |
| `project_id` | ID of the project being updated |
| `user_id` | ID of the requesting user |
| `data` | Dictionary containing the requested project updates |

The function returns a response dictionary and an HTTP-style status code.

For example, a successful update returns a response containing:

- A success message.
- The project ID.
- The fields that were updated.

## 4. Input Validation

The function validates the submitted update data before executing the database update.

| Validation | Response |
|---|---|
| Input is not a dictionary | 400 – Bad Request |
| Project name is not a string | 400 – Bad Request |
| Project name is blank | 400 – Bad Request |
| Description is not a string | 400 – Bad Request |
| No update fields supplied | 400 – Bad Request |

Valid project names and descriptions are stripped of leading and trailing whitespace.

The function permits updates to the project name, description or both.

## 5. Project Existence and Creator Permission

Before performing an update, the function retrieves the project's creator ID from the database.

It performs two checks:

1. Verifies that the requested project exists.
2. Compares the supplied user ID with the project's `created_by` value.

The following responses are returned:

| Condition | HTTP-style status |
|---|---:|
| Project does not exist | 404 |
| Requesting user is not the project creator | 403 |

Only the project creator is permitted to update the project.

## 6. Database Update

After successful validation and permission checks, the function constructs the SQL update assignments using the validated fields.

The update statement uses parameterised values for the project details and project ID.

After executing the update:

- The database transaction is committed when successful.
- SQLite integrity errors are handled separately.
- The transaction is rolled back if an integrity error occurs.

If a duplicate project name violates the database uniqueness constraint, the function returns:

**409 – Conflict**

A successful update returns:

**200 – OK**

The response includes the project ID and the updated fields.

## 7. Shared Application Functionality

The shared Flask application implements the endpoint:

`PATCH /projects/<project_id>`

The shared route:

1. Accepts the project update request.
2. Validates the submitted JSON data.
3. Checks the Bearer token and authentication-token expiry.
4. Identifies the authenticated user.
5. Retrieves the requested project.
6. Checks whether the authenticated user is the project creator.
7. Validates the requested project changes.
8. Updates the database and commits successful changes.
9. Handles duplicate project names and returns the appropriate response.

The individual `project_management.py` module implements the core update and validation logic. HTTP request processing and token authentication remain part of the shared Flask route.

## 8. Individual Unit Testing

The individual tests are located in:

`sprint2/chethan/tests/test_sprint2.py`

The following tests verify the project-management module:

| Test method | Purpose |
|---|---|
| `test_creator_can_update_project_name_and_description` | Verifies that the creator can update the project name and description. |
| `test_non_creator_cannot_update_project` | Verifies that a non-creator cannot update the project. |
| `test_duplicate_project_name_is_rejected` | Verifies that duplicate project names are rejected. |
| `test_blank_project_name_is_rejected` | Verifies that a blank project name is rejected. |
| `test_invalid_description_type_is_rejected` | Verifies that a non-string description is rejected. |
| `test_empty_update_is_rejected` | Verifies that an update without fields is rejected. |
| `test_nonexistent_project_is_rejected` | Verifies that updates to nonexistent projects are rejected. |

### 8.1 Test Execution

Command:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

### 8.2 Results

All seven UR10 individual unit tests passed.

| Result | Count |
|---|---:|
| Tests executed | 7 |
| Passed | 7 |
| Failed | 0 |
| Errors | 0 |

The complete individual Sprint 2 test execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 9. Conclusion

The UR10 implementation provides project-update functionality with input validation, project-existence checks and creator-based permission checks.

It supports project-name and description updates, commits successful database changes and handles duplicate-name integrity errors.

The shared Flask endpoint integrates this functionality with HTTP request handling and authentication.

All seven individual UR10 unit tests passed successfully.
