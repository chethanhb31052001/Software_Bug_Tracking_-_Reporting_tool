# UR32 Ã¢â‚¬â€œ Concolic Testing Evidence

**Developer:** Chethan
**User Story:** UR32 Ã¢â‚¬â€œ Filter Bugs by Status
**Function:** `filter_bugs_by_status(connection, project_id, status)`
**Script:** `concolic_ur32.py`

## 1. Objective

The objective is to explore alternative execution paths in the UR32 implementation using concrete inputs, recording the branch decisions and returned results.

## 2. Testing Method

The exploration uses concrete execution and manually derived path conditions.

The initial input uses a valid bug status. Subsequent inputs change the status to explore the invalid-status branch and another valid-status outcome.

## 3. Execution Results

| Execution | Project ID | Status | Branch | HTTP result | Outcome |
|---|---:|---|---|---:|---|
| 1 | 1 | `new` | Valid status | 200 | 1 matching bug |
| 2 | 1 | `invalid` | Invalid status | 400 | Invalid status rejected |
| 3 | 1 | `closed` | Valid status | 200 | Empty bug list |

## 4. Path Conditions

Let `V` be the set of valid bug statuses.

**Execution 1:**

`status = "new"` and `status in V`

The valid-status branch executes and the SQL query returns one matching record.

**Execution 2:**

`status = "invalid"` and `status not in V`

The invalid-status branch executes and returns HTTP 400.

**Execution 3:**

`status = "closed"` and `status in V`

The valid-status branch executes. No matching records exist, so the function returns an empty list with HTTP 200.

## 5. Branch Exploration

Both explicit branches of the function were exercised:

- Invalid status rejection.
- Valid status database query.

The valid branch was also explored with both matching and empty database results.

## 6. Execution Command

```powershell
python -m sprint3.chethan.tests.concolic_ur32
```

## 7. Conclusion and Limitations

Three concrete executions completed successfully. The exploration demonstrated both explicit branch outcomes and two different database result conditions.

The script performs concrete-input concolic-style exploration with manually derived path conditions. It does not use a symbolic constraint solver or an automated symbolic execution engine.
