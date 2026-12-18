# UR37 Ã¢â‚¬â€œ Concolic Testing Evidence

**Developer:** Chethan
**User Story:** UR37 Ã¢â‚¬â€œ Restrict Project Data to Members
**Implementation:** `sprint3/chethan/implementation/project_access_control.py`
**Execution Script:** `sprint3/chethan/tests/concolic_ur37.py`

## 1. Objective

Explore concrete execution paths in the UR37 project access-control implementation using manually derived path conditions. The objective is to exercise project existence checks, membership checks and the resulting access-control responses.

## 2. Exploration Results

The exploration script executed five access-control scenarios.

| Execution | Scenario | Path condition | Expected | Actual | Result |
|---|---|---|---:|---:|---|
| 1 | Existing member | Project exists AND membership exists | 200 | 200 | PASS |
| 2 | Non-member | Project exists AND membership does not exist | 403 | 403 | PASS |
| 3 | Nonexistent project | Project does not exist | 404 | 404 | PASS |
| 4 | Member of another project | Project exists AND no matching membership | 403 | 403 | PASS |
| 5 | Project creator recorded as member | Project exists AND creator has membership record | 200 | 200 | PASS |

## 3. Membership Helper Exploration

The `is_project_member()` helper was also exercised independently.

| Project ID | User ID | Expected | Actual | Result |
|---:|---:|---|---|---|
| 1 | 30 | True | True | PASS |
| 1 | 99 | False | False | PASS |
| 1 | 40 | False | False | PASS |

The third scenario confirms that membership in another project does not establish membership in the requested project.

## 4. Execution Summary

- Access-control scenarios executed: 5
- Access-control scenarios passed: 5
- Membership-helper scenarios executed: 3
- Membership-helper scenarios passed: 3
- Total concrete checks: 8
- Failed checks: 0

**Execution command:**

```powershell
python -m sprint3.chethan.tests.concolic_ur37
```

All eight checks completed successfully.

## 5. Path Conditions Explored

The concrete executions covered the following access-control conditions:

1. Project does not exist.
2. Project exists and the user is not a member.
3. Project exists and the user is a member.

The membership helper was additionally exercised with matching and non-matching project membership records.

## 6. Limitations

This is concrete-input concolic-style exploration based on manually derived path conditions and execution results. The script does not use an automated symbolic execution engine, runtime path-constraint extraction or an SMT constraint solver. Therefore, the results should not be interpreted as automated solver-based concolic testing.

## 7. Conclusion

The UR37 implementation produced the expected access-control responses for all five scenarios. The membership helper also returned the expected Boolean values in all three checks. No failures were observed in the eight concrete executions.
