# UR32 â€“ Filter Bugs by Status

- **Module:** CO7095 Software Measurement and QA
- **Contributor:** Chethan
- **Sprint:** Sprint 3 (15 December 2026 â€“ 3 January 2027)
- **Implementation file:** `bug_status_filter.py`

## 1. Requirement

The system must allow bugs within a project to be filtered according to their status.

The filtering operation must return bugs matching the selected status and must not return bugs belonging to another project.

Unsupported status values must be rejected.

## 2. Implementation File

`sprint3/chethan/implementation/bug_status_filter.py`

## 3. Function Implemented

The module provides:

`filter_bugs_by_status(connection, project_id, status)`

The function accepts:

- A database connection.
- The ID of the project to filter.
- The requested bug status.

It returns a response dictionary and an HTTP-style status code.

## 4. Supported Bug Statuses

The implementation defines the following valid statuses:

```python
VALID_BUG_STATUSES = {
    "new",
    "in_progress",
    "resolved",
    "closed"
}
```

The requested status is checked against this set before the database query is executed.

If the status is not supported, the function returns:

```python
{"error": "Invalid status filter."}, 400
```

## 5. Database Query

For a valid status, the function retrieves matching bug records using a parameterised SQL query:

```sql
SELECT id, title, description, severity, priority, status,
       reporter_id, assignee_id, created_at, updated_at
FROM bugs
WHERE project_id = ? AND status = ?
ORDER BY id
```

The query:

1. Selects the relevant bug information.
2. Restricts the results to the specified project ID.
3. Matches the requested status.
4. Orders the returned records by bug ID.

The project ID and status are supplied as SQL parameters.

## 6. Response Handling

| Condition | Response |
|---|---|
| Unsupported status supplied | 400 â€“ Bad Request |
| Valid status with matching bugs | 200 â€“ OK with matching bug records |
| Valid status with no matching bugs | 200 â€“ OK with an empty list |

Database rows are converted into dictionaries before being returned.

A successful response has the following structure:

```python
{
    "bugs": [dict(bug) for bug in bugs]
}, 200
```

## 7. Project Data Separation

The SQL query applies both the project ID and requested status conditions.

This ensures that the function returns only bugs matching the selected status within the specified project.

Bugs belonging to other projects are excluded from the results.

## 8. Individual Verification

The implementation is tested in:

`sprint3/chethan/tests/test_sprint3.py`

Five individual test cases verify:

- Retrieval of bugs matching a valid status.
- Exclusion of bugs with other statuses.
- Rejection of an invalid status.
- An empty result when no bugs match a valid status.
- Exclusion of bugs belonging to another project.

All five UR32 tests passed in the verified individual Sprint 3 test execution.

## 9. Conclusion

The UR32 implementation provides status-based bug filtering using a validated set of supported statuses and a parameterised SQL query.

It returns matching bug records in a consistent response structure and restricts results to the specified project.
