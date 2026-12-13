# Sprint 3 – Code Coverage Report

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Sprint:** Sprint 3

**Assigned User Stories:** UR36, UR38, UR39

## 1. Coverage Measurement

Code coverage was measured using Python Coverage.py with statement and branch coverage enabled.

Additional automated tests were introduced to improve coverage of previously untested execution paths.

## 2. Updated Coverage Results

| User Story | Statements | Missing Statements | Branches | Partial Branches | Coverage |
|---|---:|---:|---:|---:|---:|
| UR36 | 30 | 0 | 8 | 0 | 100% |
| UR38 | 35 | 2 | 18 | 2 | 92% |
| UR39 | 52 | 2 | 10 | 2 | 94% |
| **Total** | **117** | **4** | **36** | **4** | **95%** |

## 3. Coverage Improvement

| User Story | Previous Coverage | Updated Coverage |
|---|---:|---:|
| UR36 | 76% | 100% |
| UR38 | 74% | 92% |
| UR39 | 68% | 94% |
| Overall | 72% | 95% |

Overall coverage improved by 23 percentage points.

## 4. Remaining Uncovered Lines

- UR36: None.
- UR38: Lines 13 and 19.
- UR39: Lines 84 and 91.

## 5. Supporting Evidence

- [Python Coverage Results](SPRINT3_COVERAGE_RESULTS.txt)
- [Additional Automated Tests](../tests/test_additional_sprint3.py)
- [Individual Automated Tests](../tests/test_sprint3.py)

## 6. Conclusion

The additional automated tests improved overall standalone implementation coverage from 72% to 95%.

UR36 achieved 100% coverage, while UR38 and UR39 achieved 92% and 94% respectively.

Further testing is required to cover the remaining four statements and partial branches. Full application integration verification remains separate from these results.
