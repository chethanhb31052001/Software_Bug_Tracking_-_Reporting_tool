# UR39 – Keep Project Records Separate

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Sprint:** Sprint 3

**Story Points:** 4

**Assigned Issue:** #58

---

## 1. User Story

As a project member, I want bugs and comments associated
with the correct project and bug so that records do not
appear in the wrong place.

## 2. Implementation Objective

Maintain data integrity by ensuring that bug reports
and comments remain associated with their correct
projects and bug identifiers.

## 3. Implementation Details

- Implemented project-specific bug retrieval.
- Implemented project and bug identifier validation.
- Used SQLite foreign key relationships.
- Used parameterised SQL queries.
- Prevented cross-project bug retrieval.
- Prevented cross-project bug modification.
- Implemented bug-specific comment storage.
- Prevented cross-project comment retrieval.
- Verified that unrelated project records remain unchanged.

## 4. Technologies Used

- Python
- SQLite
- SQL queries
- Foreign key relationships
- Python unittest
- Visual Studio Code

## 5. Source Code Evidence

**Python Implementation:** UR39_Implementation.py

### Project-Specific Bug Retrieval

```python
def list_project_bugs(project_id):
    return connection.execute(
        """
        SELECT id, title FROM bugs
        WHERE project_id = ?
        ORDER BY id
        """,
        (project_id,)
    ).fetchall()
```

### Project and Bug Identifier Validation

```python
def get_bug(project_id, bug_id):
    bug = connection.execute(
        """
        SELECT id, title FROM bugs
        WHERE project_id = ? AND id = ?
        """,
        (project_id, bug_id)
    ).fetchone()

    if bug is None:
        return 404, "Bug not found in this project"

    return 200, bug
```

### Cross-Project Update Prevention

```python
def update_bug(project_id, bug_id, title):
    cursor = connection.execute(
        """
        UPDATE bugs SET title = ?
        WHERE project_id = ? AND id = ?
        """,
        (title, project_id, bug_id)
    )

    connection.commit()

    if cursor.rowcount == 0:
        return 404, "Bug not found in this project"

    return 200, "Bug updated successfully"
```

### Project-Specific Comment Retrieval

```python
def list_comments(project_id, bug_id):
    status, result = get_bug(project_id, bug_id)

    if status != 200:
        return status, result

    comments = connection.execute(
        "SELECT content FROM comments WHERE bug_id = ?",
        (bug_id,)
    ).fetchall()

    return 200, comments
```

## 6. Test Execution Results

| Test ID | Test Scenario | Expected Result | Result |
|---|---|---|---|
| UR39-TC01 | Retrieve Project A bugs | Project A records only | PASS |
| UR39-TC02 | Retrieve Project B bugs | Project B records only | PASS |
| UR39-TC03 | Correct project access | 200 | PASS |
| UR39-TC04 | Cross-project access | 404 | PASS |
| UR39-TC05 | Cross-project update | 404 | PASS |
| UR39-TC06 | Add comment | 201 | PASS |
| UR39-TC07 | Correct project comments | 200 | PASS |
| UR39-TC08 | Cross-project comments | 404 | PASS |
| UR39-TC09 | Project B remains unchanged | Original records retained | PASS |

### Testing Summary

- Total tests executed: 9
- Tests passed: 9
- Tests failed: 0
- Success rate: 100%
- Individual implementation status: PASSED

## 7. Execution Command

```bash
python implementation/UR39_Implementation.py
```

## 8. Execution Output

```text
UR39 - Project Data Isolation Testing
Project A bugs: [(1, 'Login error')]
Project B bugs: [(2, 'Payment error')]
Correct project: (200, (1, 'Login error'))
Cross-project access: (404, 'Bug not found in this project')
Cross-project update: (404, 'Bug not found in this project')
Add comment: (201, 'Comment added successfully')
Correct project comments: (200, [('Bug confirmed',)])
Cross-project comments: (404, 'Bug not found in this project')
Project B unchanged: [(2, 'Payment error')]
```


## 10. Conclusion

The standalone UR39 implementation successfully
demonstrates project-specific bug and comment isolation.

All nine individual automated tests passed successfully.

Further integration testing is required to verify
project membership permissions and data isolation
within the complete Flask application.

