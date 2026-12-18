# UR37 â€“ Restrict Project Data to Members

- **Module:** CO7095 Software Measurement and QA
- **Contributor:** Chethan
- **Sprint:** Sprint 3 (15 December 2026 â€“ 3 January 2027)
- **Implementation file:** `project_access_control.py`

## 1. Requirement

Project data must be restricted to users who belong to the relevant project.

The system must recognise project membership, grant access to existing members and reject access requests from non-members.

Requests involving nonexistent projects must return an appropriate not-found response.

## 2. Implementation File

`sprint3/chethan/implementation/project_access_control.py`

## 3. Functions Implemented

The module provides two functions:

- `is_project_member(connection, project_id, user_id)`
- `check_project_membership(connection, project_id, user_id)`

### 3.1 Membership Verification

The `is_project_member()` function accepts a database connection, project ID and user ID.

It queries the `project_members` table using both identifiers:

```sql id="m4a0vb"
SELECT 1
FROM project_members
WHERE project_id = ? AND user_id = ?
```

The function returns:

- `True` when a matching membership record exists.
- `False` when no matching record exists.

### 3.2 Project Access Verification

The `check_project_membership()` function checks whether the project exists before checking the user's membership.

It performs the following operations:

1. Queries the `projects` table using the supplied project ID.
2. Returns 404 if the project does not exist.
3. Calls `is_project_member()` to verify the user's membership.
4. Returns 403 if the user is not a member.
5. Returns 200 when membership is confirmed.

## 4. Access Control Responses

| Condition | Response |
|---|---|
| Project does not exist | 404 â€“ Not Found |
| User is not a member | 403 â€“ Forbidden |
| User is a project member | 200 â€“ OK |

A successful access check returns:

```python id="w1x5jz"
{
    "message": "Project access granted."
}, 200
```

A non-member receives an error response indicating that they are not a member of the project.

## 5. Project Membership Isolation

Membership verification uses both the project ID and user ID.

This means membership in one project does not automatically grant access to another project.

For example, a user who belongs to Project 1 but not Project 2 is recognised as a member of Project 1 only.

The membership check therefore supports project-level access separation.

## 6. Individual Verification

The implementation is tested in:

`sprint3/chethan/tests/test_sprint3.py`

Seven individual test cases verify:

- Recognition of an existing project member.
- Rejection of a non-member by the membership-checking function.
- Successful access verification for a member.
- Denial of access to a non-member.
- A not-found response for a nonexistent project.
- Membership isolation between different projects.
- Access for a project creator who is recorded as a member.

All seven UR37 tests passed in the verified individual Sprint 3 test execution.

## 7. Testing Scope

The individual tests directly verify the Python membership-checking functions using an isolated SQLite in-memory database.

The functions provide the membership and access-checking logic. Integration with the shared Flask application's routes is a separate verification activity and is not claimed as completed by these helper-level tests.

## 8. Conclusion

The UR37 implementation provides reusable project-membership verification and access-checking functions.

It distinguishes nonexistent projects, non-members and authorised members through appropriate response codes and uses both project and user identifiers to enforce project-level membership checks.
