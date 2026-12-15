# UR37 â€“ Symbolic Execution Analysis

**Developer:** Chethan
**User Story:** UR37 â€“ Restrict Project Data to Members
**Functions:**
- `is_project_member(connection, project_id, user_id)`
- `check_project_membership(connection, project_id, user_id)`

**Implementation:** `sprint3/chethan/implementation/project_access_control.py`

## 1. Objective

Analyse the execution paths of the UR37 implementation using symbolic inputs, identify path conditions and derive concrete test inputs for each feasible path.

## 2. Symbolic Inputs

Let:

- `C` represent the database connection.
- `P` represent the project ID.
- `U` represent the user ID.
- `E` represent whether the project exists.
- `M` represent whether the user is a member of the specified project.

The membership helper evaluates whether a matching project membership record exists.

## 3. Symbolic Execution Tree

```text id="k2zv5w"
             check_project_membership(C, P, U)
                           |
                    Project exists?
                      /       \
                    No         Yes
                    |           |
                 HTTP 404   is_project_member(C,P,U)
                                |
                         Is M True?
                           /     \
                         No       Yes
                         |         |
                      HTTP 403  HTTP 200
```

## 4. Path Conditions

| Path | Path condition | Expected result |
|---|---|---|
| P1 | `E = False` | HTTP 404 |
| P2 | `E = True` and `M = False` | HTTP 403 |
| P3 | `E = True` and `M = True` | HTTP 200 |

The helper function `is_project_member()` has two outcomes:

- Matching membership record exists: returns `True`.
- No matching membership record exists: returns `False`.

## 5. Concrete Test Inputs

| Scenario | Project ID | User ID | Expected |
|---|---:|---:|---|
| Existing member | 1 | 30 | True |
| Non-member | 1 | 99 | False |
| Member of another project | 1 | 40 | False |
| Nonexistent project | 99 | 30 | HTTP 404 |
| Existing project, non-member | 1 | 99 | HTTP 403 |
| Existing project, member | 1 | 30 | HTTP 200 |
| Creator recorded as member | 1 | 10 | HTTP 200 |

## 6. Symbolic Analysis

**P1:** If the project lookup returns no record, the function immediately returns a project-not-found error with HTTP 404. The membership helper is not called.

**P2:** If the project exists but the membership query returns no record, `is_project_member()` returns `False`. The access-control function returns HTTP 403.

**P3:** If the project exists and a membership record is found, `is_project_member()` returns `True`. The access-control function grants access with HTTP 200.

The membership query checks both project ID and user ID. Consequently, membership in a different project does not grant access to the selected project.

## 7. Testing Evidence

The following individual tests have been executed successfully:

- Specification-based testing: 7 test methods passed.
- Random-based testing: 3 test methods passed.
- White-box testing: 7 test methods passed.

The white-box tests verify both membership-helper outcomes, project isolation, project existence and the three access-control responses.

## 8. Limitations

This document records manual symbolic reasoning based on the implementation and its path conditions. It does not claim that an automated symbolic execution engine or constraint solver was executed. Concrete concolic exploration will be documented separately.

## 9. Conclusion

The analysis identifies three feasible control-flow paths in `check_project_membership()` and two outcomes in `is_project_member()`. Concrete test cases exercise these outcomes and verify that project membership is isolated by project ID.
