# UR13 â€“ Remove Project Member

- **Module:** CO7095 Software Measurement and QA
- **Contributor:** Chethan
- **Sprint:** Sprint 3 (15 December 2026 â€“ 3 January 2027)
- **Implementation file:** `project_member_management.py`

## 1. Requirement

The system must allow a project creator to remove an existing member from their project.

The system must prevent unauthorised users from removing members. It must also prevent the project creator from removing themselves and prevent the removal of members who still have unresolved bugs assigned to them.

## 2. Implementation File

`sprint3/chethan/implementation/project_member_management.py`

## 3. Function Implemented

The module provides:

`remove_project_member(connection, project_id, requester_id, user_id)`

The function accepts:

- A database connection.
- The project ID.
- The ID of the user requesting the removal.
- The ID of the member to be removed.

It returns a response dictionary and an HTTP-style status code.

## 4. Implementation Logic

The function performs the following operations:

1. Retrieves the project creator's ID using the supplied project ID.
2. Checks whether the project exists.
3. Verifies that the requesting user is the project creator.
4. Prevents the creator from removing themselves.
5. Checks whether the target user is a member of the specified project.
6. Counts unresolved bugs assigned to the target member.
7. Prevents removal if unresolved assigned bugs exist.
8. Deletes the project membership when all checks pass.
9. Commits the database transaction after successful removal.

## 5. Permission and Validation Checks

| Condition | Response |
|---|---|
| Project does not exist | 404 â€“ Not Found |
| Requester is not the project creator | 403 â€“ Forbidden |
| Creator attempts to remove themselves | 400 â€“ Bad Request |
| Target user is not a project member | 404 â€“ Not Found |
| Target member has unresolved assigned bugs | 409 â€“ Conflict |
| Eligible member is successfully removed | 200 â€“ OK |

## 6. Unresolved Bug Protection

Before removing a member, the implementation counts bugs assigned to that user within the specified project.

The SQL condition excludes bugs with the following statuses:

- `resolved`
- `closed`

Therefore, bugs in other statuses are treated as unresolved for this removal check.

If unresolved assigned bugs exist, the function returns status 409 and includes the number of open assigned bugs in its response.

This prevents removal until the assigned bugs have been reassigned or resolved.

## 7. Database Operation

The membership is deleted using a parameterised SQL statement:

```sql
DELETE FROM project_members
WHERE project_id = ? AND user_id = ?
```

The transaction is committed after the deletion.

The function returns a success response containing the project ID and removed user ID.

## 8. Individual Verification

The implementation is tested in:

`sprint3/chethan/tests/test_sprint3.py`

Seven individual test cases verify:

- Successful removal by the project creator.
- Rejection of removal by a non-creator.
- Prevention of creator self-removal.
- Rejection when the target is not a project member.
- Prevention of removal when unresolved assigned bugs exist.
- Successful removal when the member has only resolved assigned bugs.
- Rejection when the project does not exist.

All seven UR13 tests passed in the verified individual Sprint 3 test execution.

## 9. Conclusion

The UR13 implementation enforces creator-based removal permissions, validates project membership and protects unresolved bug assignments.

The function removes an eligible member only after all required checks have passed.
