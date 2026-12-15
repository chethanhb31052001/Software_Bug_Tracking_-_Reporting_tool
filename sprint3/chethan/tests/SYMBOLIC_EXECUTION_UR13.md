# UR13 â€“ Symbolic Execution Analysis

**Developer:** Chethan
**User Story:** UR13 â€“ Remove Project Member
**Function:** `remove_project_member(connection, project_id, requester_id, user_id)`
**Implementation:** `sprint3/chethan/implementation/project_member_management.py`

## 1. Objective

The objective is to analyse the execution paths of the UR13 implementation using symbolic inputs, identify path conditions and derive concrete test inputs for each feasible path.

## 2. Symbolic Inputs

Let:

- `C` represent the database connection.
- `P` represent the project ID.
- `R` represent the requester ID.
- `U` represent the target user ID.
- `O` represent the number of open bugs assigned to the target user.

The function evaluates project existence, creator permissions, target-user eligibility, membership and assigned open bugs.

## 3. Symbolic Execution Tree

```text
START
  |
Find project
  |
Project exists?
  | No -> HTTP 404
  |
 Yes
  |
Requester is creator?
  | No -> HTTP 403
  |
 Yes
  |
Target is creator?
  | Yes -> HTTP 400
  |
 No
  |
Target is a member?
  | No -> HTTP 404
  |
 Yes
  |
Open assigned bugs exist?
  | Yes -> HTTP 409
  |
 No
  |
Delete membership and commit
  |
HTTP 200
```

## 4. Path Conditions

| Path | Path condition | Expected result |
|---|---|---|
| P1 | Project does not exist | HTTP 404 |
| P2 | Project exists and requester is not creator | HTTP 403 |
| P3 | Requester is creator and target is creator | HTTP 400 |
| P4 | Requester is creator, target is not creator and target is not a member | HTTP 404 |
| P5 | Target is a member and has open assigned bugs | HTTP 409 |
| P6 | Target is a member and has no open assigned bugs | HTTP 200 |

P6 includes members whose assigned bugs are resolved or closed.

## 5. Concrete Test Inputs

| Test scenario | Project | Requester | Target | Expected |
|---|---:|---:|---:|---|
| Nonexistent project | 99 | 10 | 20 | 404 |
| Non-creator requester | 1 | 20 | 30 | 403 |
| Creator targets themselves | 1 | 10 | 10 | 400 |
| Target not a member | 1 | 10 | 99 | 404 |
| Target has open bug | 1 | 10 | 20 | 409 |
| Eligible member | 1 | 10 | 20 | 200 |
| Target has resolved bug | 1 | 10 | 30 | 200 |
| Target has closed bug | 1 | 10 | 40 | 200 |

## 6. Symbolic Analysis

**P1:** If the project lookup returns no record, the function terminates with HTTP 404.

**P2:** If the project exists but the requester ID differs from the creator ID, the function returns HTTP 403.

**P3:** If the requester is the creator but the target user is also the creator, the function rejects self-removal with HTTP 400.

**P4:** If the target user is not recorded as a project member, the function returns HTTP 404.

**P5:** If the target member has one or more assigned bugs whose status is neither resolved nor closed, the function rejects removal with HTTP 409.

**P6:** If the target member has no open assigned bugs, the membership record is deleted and the transaction is committed. The function returns HTTP 200.

## 7. Testing Evidence

The following individual tests have been executed successfully:

- Specification-based testing: 7 test methods passed.
- Random-based testing: 2 test methods passed.
- White-box testing: 8 test methods passed.

The white-box tests exercise all six major decision outcomes and both permitted resolved/closed bug conditions.

## 8. Limitations

This document records manual symbolic reasoning based on the source code and its path conditions. It does not claim that a symbolic execution engine or constraint solver was executed. Concrete concolic exploration will be documented separately.

## 9. Conclusion

The analysis identifies six feasible control-flow paths for UR13. Concrete tests have been prepared to exercise each path and verify the expected HTTP response and database behaviour.
