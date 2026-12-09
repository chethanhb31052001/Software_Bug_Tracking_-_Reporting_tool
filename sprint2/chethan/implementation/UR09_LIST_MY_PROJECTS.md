
# UR09 – List My Projects

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a registered user, I want to view the projects associated with my account so that I can access the projects I belong to.

## 2. Objective

The objective of UR09 is to retrieve the projects associated with a particular user while ensuring that projects belonging only to other users are not included.

## 3. Implementation Details

**Implementation file:** `sprint2/chethan/implementation/project_access.py`

The module implements the function:

`get_user_projects(connection, user_id)`

The function retrieves project information using a SQL query that:

1. Selects the project ID, name, description, creator ID and creation date.
2. Joins the `projects` table with the `project_members` table using the project ID.
3. Filters the membership records using the supplied user ID.
4. Orders the returned projects by project ID.
5. Uses a parameterized SQL query to supply the user ID.
6. Converts the returned database rows into dictionaries.
7. Returns an empty list when the user has no associated projects.

### 3.1 Data Retrieval

The query uses the following relationship:

- `projects.id` identifies each project.
- `project_members.project_id` links a membership to a project.
- `project_members.user_id` identifies the user associated with that membership.

The user ID filter ensures that the function returns only projects associated with the specified user's memberships.

## 4. Shared Application Integration

The shared Flask application provides the `GET /projects` endpoint for listing a user's projects.

The shared route handles authentication using the supplied Bearer token, validates the token and retrieves the authenticated user's project memberships.

The individual `project_access.py` module contains the project retrieval logic. The shared Flask route is responsible for HTTP request handling and authentication.

## 5. Individual Test Cases

The following tests are implemented in `sprint2/chethan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_user_receives_only_their_associated_projects` | Checks that a user receives projects linked to their membership. |
| `test_projects_are_isolated_between_users` | Checks that two users receive only their own associated projects. |
| `test_user_with_no_projects_receives_empty_list` | Checks that a user without project memberships receives an empty list. |

### 5.1 Test Results

All three individual UR09 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Shared Application Test Evidence

The relevant shared application test is:

`test_member_can_view_project_and_project_list`

This test was strengthened to check project-list isolation between two users. The strengthened test passed individually.

The shared Flask application test suite completed with 50 passed tests, 0 failures and 0 errors on 4 December 2026.

## 7. Conclusion

UR09 retrieves projects associated with a specified user through the project membership relationship. The query uses a parameterized user ID filter and orders the results by project ID.

All three individual UR09 unit tests passed, including tests for user isolation and users with no project memberships.
