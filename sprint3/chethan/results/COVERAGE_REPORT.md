# Sprint 3 â€“ Individual Code Coverage Report

- **Developer:** Chethan
- **User Stories:** UR13, UR32 and UR37
- **Coverage Tool:** Python Coverage.py
- **Coverage Mode:** Statement and branch coverage

## 1. Objective

Measure statement and branch coverage of the three individual Sprint 3 implementation modules developed by Chethan.

## 2. Execution Command

```powershell id="a1v5cd"
python -m coverage run --branch --source=sprint3.chethan.implementation -m unittest `
sprint3.chethan.tests.test_sprint3 `
sprint3.chethan.tests.test_sprint3_random `
sprint3.chethan.tests.test_sprint3_random_ur13 `
sprint3.chethan.tests.test_sprint3_random_ur37 `
sprint3.chethan.tests.test_white_box_ur32 `
sprint3.chethan.tests.test_white_box_ur13 `
sprint3.chethan.tests.test_white_box_ur37 -v
```

Coverage report command:

```powershell id="j8nv3m"
python -m coverage report -m
```

## 3. Coverage Results

| Implementation module | Statements | Missed | Branches | Partial branches | Coverage |
|---|---:|---:|---:|---:|---:|
| `bug_status_filter.py` (UR32) | 6 | 0 | 2 | 0 | 100% |
| `project_access_control.py` (UR37) | 10 | 0 | 4 | 0 | 100% |
| `project_member_management.py` (UR13) | 17 | 0 | 10 | 0 | 100% |
| **TOTAL** | **33** | **0** | **16** | **0** | **100%** |

## 4. Test Execution Summary

The combined test suite completed successfully:

- Total test methods: 45
- Passed: 45
- Failed: 0
- Errors: 0

**Latest coverage-instrumented execution:**

- Execution time: 0.036 seconds
- Result: `OK`

The suite included specification-based black-box tests, random-based black-box tests and white-box tests for all three individual user stories.

## 5. Coverage Interpretation

The report confirms:

- All 33 executable statements in the three measured implementation modules were covered.
- All 16 measured branch outcomes were covered.
- No statements were missed.
- No branches were partially covered.

The reported 100% is statement and branch coverage for the three specified individual implementation modules. It does not establish exhaustive input coverage, 100% path coverage or coverage of the entire team application.

## 6. Conclusion

The combined individual Sprint 3 test suite achieved 100% statement coverage and 100% branch coverage across the UR13, UR32 and UR37 implementation modules. All 45 test methods passed with no failures or errors.

This provides measurable coverage evidence for Chethan individual Sprint 3 implementation and testing contribution.
