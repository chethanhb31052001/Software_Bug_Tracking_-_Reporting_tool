# UR13 Ã¢â‚¬â€œ Concolic Testing Evidence

**Developer:** Chethan
**User Story:** UR13 Ã¢â‚¬â€œ Remove Project Member
**Function:** `remove_project_member(connection, project_id, requester_id, user_id)`
**Script:** `concolic_ur13.py`

## 1. Objective

Explore alternative execution paths in the UR13 implementation using concrete inputs and record the actual execution paths and returned HTTP responses.

## 2. Testing Method

The exploration uses concrete input combinations representing different project, requester and target-member conditions. Each execution is evaluated against the implementation's decision conditions.

## 3. Execution Results

| Execution | Project ID | Requester ID | Target ID | Path | HTTP |
|---|---:|---:|---:|---|---:|
| 1 | 99 | 10 | 20 | Project missing | 404 |
| 2 | 1 | 20 | 30 | Non-creator requester | 403 |
| 3 | 1 | 10 | 10 | Creator self-removal | 400 |
| 4 | 1 | 10 | 99 | Target not a member | 404 |
| 5 | 1 | 10 | 40 | Open assigned bug | 409 |
| 6 | 1 | 10 | 20 | Eligible member removal | 200 |
| 7 | 1 | 10 | 50 | Eligible member with resolved bug | 200 |

All seven executions returned the expected HTTP response.

## 4. Path Conditions

- Execution 1: Project lookup returns no record.
- Execution 2: Project exists and requester ID differs from creator ID.
- Execution 3: Requester is creator and target ID equals creator ID.
- Execution 4: Requester is creator, target is not creator, and target is not a member.
- Execution 5: Target is a member and has at least one open assigned bug.
- Execution 6: Target is a member and has no open assigned bugs.
- Execution 7: Target is a member and its assigned bug is resolved.

## 5. Branch Exploration

The executions exercised all six major control-flow outcomes:

1. Project-not-found rejection.
2. Requester-authorisation rejection.
3. Creator self-removal rejection.
4. Non-member rejection.
5. Open-bug restriction.
6. Successful membership removal.

The successful path was also checked with a resolved assigned bug.

## 6. Execution Command

```powershell
python -m sprint3.chethan.tests.concolic_ur13
```

## 7. Conclusion and Limitations

Seven concrete executions completed successfully and returned the expected HTTP responses.

This is concrete-input concolic-style exploration using manually derived path conditions. The script does not use an automated symbolic constraint solver or symbolic execution engine.
