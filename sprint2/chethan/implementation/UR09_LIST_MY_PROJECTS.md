# UR09 – List My Projects Implementation

**Module:** CO7095 Software Measurement and QA
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**User Story:** UR09 – List My Projects
**Shared application endpoint:** `GET /projects`
**Individual implementation file:** `project_access.py`
**Individual verification date:** 9 December 2026
**Shared application inspection date:** 4 December 2026

## 1. Requirement Overview

UR09 allows an authenticated user to retrieve the projects associated with their account.

The application must restrict the returned project list to projects in which the authenticated user is a member. A user must not receive projects belonging exclusively to other users.

If the user has no project memberships, the application must return an empty project list.

## 2. Implementation Files

The individual implementation is contained in:

`sprint2/chethan/implementation/project_access.py`

The module provides the function:

`get_user_projects(connection, user_id)`

The corresponding application functionality was inspected in the shared project `main.py`, where the `GET /projects` endpoint performs authentication and retrieves the authenticated user's projects.

## 3. Database Structure

The project retrieval functionality uses two database tables:

| Table | Purpose |
|---|---|
| `projects` | Stores project details, including ID, name, description, creator and creation date. |
| `project_members` | Associates users with projects through project and user IDs. |

The `project_members` table provides the relationship used to determine which projects are accessible to a user.

## 4. Individual Implementation

### 4.1 Function Definition

```python
def get_user_projects(connection, user_id):
```

The function accepts:

- A database connection.
- The ID of the user whose project list must be retrieved.

### 4.2 SQL Query

The function retrieves project information by joining the `projects` and `project_members` tables.

The query is:

```sql
SELECT projects.id, projects.name, projects.description,
       projects.created_by, projects.created_at
FROM projects
JOIN project_members
  ON project_members.project_id = projects.id
WHERE project_members.user_id = ?
ORDER BY projects.id
```

### 4.3 Implementation Logic

The function performs the following operations:

1. Receives the database connection and user ID.
2. Executes a parameterised SQL query.
3. Joins the projects table with the project-membership table.
4. Filters project records using the supplied user ID.
5. Orders the results by project ID.
6. Converts the returned database rows into dictionaries.
7. Returns the resulting project list.

The parameterised query uses a placeholder for the user ID rather than directly inserting it into the SQL statement.

### 4.4 Return Value

The function returns a list of dictionaries containing:

- Project ID.
- Project name.
- Project description.
- Project creator ID.
- Project creation date.

If no matching project records exist, the function returns an empty list.

## 5. Shared Application Functionality

The shared Flask application implements the `GET /projects` endpoint.

The endpoint:

1. Checks the request's Bearer token.
2. Validates the associated authentication token and its expiry.
3. Identifies the authenticated user.
4. Retrieves projects associated with that user through the `project_members` table.
5. Returns the matching project records.

The individual `project_access.py` module implements the core project-retrieval query. Authentication and HTTP request handling remain part of the shared Flask route.

## 6. User Data Isolation

Project visibility is determined through the user's membership records.

For example:

| User | Associated projects |
|---|---|
| User 1 | Project 1 and Project 3 |
| User 2 | Project 2 |

When the function is called for User 1, it returns Projects 1 and 3. When called for User 2, it returns Project 2.

This ensures that the query returns only the projects associated with the supplied user ID.

## 7. Individual Unit Testing

The individual tests are located in:

`sprint2/chethan/tests/test_sprint2.py`

The following tests verify the project-access module:

| Test method | Purpose |
|---|---|
| `test_user_receives_only_their_associated_projects` | Verifies that a user receives only their associated projects. |
| `test_projects_are_isolated_between_users` | Verifies that two users receive separate project lists. |
| `test_user_with_no_projects_receives_empty_list` | Verifies that a user without project memberships receives an empty list. |

### 7.1 Test Execution

Command:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

### 7.2 Results

All three UR09 individual unit tests passed.

| Result | Count |
|---|---:|
| Tests executed | 3 |
| Passed | 3 |
| Failed | 0 |
| Errors | 0 |

The complete individual Sprint 2 test execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 8. Shared Application Test Improvement

The shared application test:

`test_member_can_view_project_and_project_list`

was strengthened to verify project visibility isolation between two users.

The test:

- Creates two users.
- Creates projects associated with the respective users.
- Checks that each user can retrieve their own project.
- Checks that each user cannot retrieve the other user's project.

The strengthened test passed individually.

This improvement strengthens verification of project membership filtering and user data isolation.

## 9. Conclusion

The UR09 implementation retrieves projects using the relationship between the `projects` and `project_members` tables.

The individual module uses a parameterised SQL query, filters results by user ID and returns project records as dictionaries.

The shared Flask endpoint handles authentication and integrates the retrieval functionality into the application.

All three individual UR09 unit tests passed, and the strengthened shared application project-isolation test also passed.
