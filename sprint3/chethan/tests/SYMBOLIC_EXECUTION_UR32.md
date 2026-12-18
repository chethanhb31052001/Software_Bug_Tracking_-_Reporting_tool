# UR32 â€“ Symbolic Execution Analysis

**Developer:** Chethan
**User Story:** UR32 â€“ Filter Bugs by Status
**Function:** `filter_bugs_by_status(connection, project_id, status)`
**Implementation:** `sprint3/chethan/implementation/bug_status_filter.py`

## 1. Objective

The objective is to analyse the execution paths of the UR32 implementation using symbolic inputs, identify path conditions and derive concrete test inputs for each feasible path.

## 2. Symbolic Inputs

Let:

- `C` represent the database connection.
- `P` represent the project ID.
- `S` represent the requested bug status.
- `V` represent the valid status set: `{new, in_progress, resolved, closed}`.

The function's main decision is:

`S not in V`

## 3. Symbolic Execution Tree

```text
                    START
                      |
                Input (C, P, S)
                      |
                 S not in V?
                  /       \
                TRUE      FALSE
                 |          |
          Return error   Execute SQL
             HTTP 400        |
                         Fetch records
                             |
                        Convert rows
                             |
                         HTTP 200
```

## 4. Path Conditions

| Path | Path condition | Expected output |
|---|---|---|
| P1 | `S not in V` | Error response, HTTP 400 |
| P2 | `S in V` | Bug list response, HTTP 200 |

For P2, database results may be empty or contain matching records. These are different data outcomes within the same explicit control-flow path.

## 5. Concrete Test Inputs

| Test | Project ID | Status | Expected result |
|---|---:|---|---|
| P1 | 1 | `invalid` | HTTP 400 |
| P2 | 1 | `new` | HTTP 200 with matching bugs |
| P2 | 1 | `closed` | HTTP 200 with empty list |

## 6. Symbolic Analysis

**Path P1:** When the symbolic status is not a member of the valid status set, the function returns immediately. The SQL query is not executed.

**Path P2:** When the symbolic status belongs to the valid status set, execution continues to the SQL query. The query filters records using both the project ID and selected status, then converts the returned database rows into dictionaries.

The database may return zero or more matching rows. Both outcomes follow the same explicit branch.

## 7. Testing Evidence

The following individual tests have been executed successfully:

- Specification-based testing: 5 test methods passed.
- Random-based testing: 2 test methods passed.
- White-box testing: 4 test methods passed.

The white-box tests cover invalid status rejection, valid status filtering, empty results and project isolation.

## 8. Limitations

This document records a manual symbolic analysis of the source code and its path conditions. It does not claim that a symbolic execution engine or constraint solver was executed. Concrete execution and concolic exploration will be documented separately.

## 9. Conclusion

The analysis identifies two feasible explicit control-flow paths in the UR32 function. Both paths have corresponding concrete test cases, and the valid-status path additionally checks database result variations.
