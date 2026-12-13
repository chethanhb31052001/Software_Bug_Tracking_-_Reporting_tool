# Sprint 3 – Code Coverage Report

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 – Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 3

**Assigned Issue:** #59

**User Stories:** UR36, UR38, UR39

**Execution Date:** 13 December 2026

---

## 1. Introduction

Code coverage measurement was performed to evaluate
the effectiveness of automated unit testing for the
three assigned Sprint 3 user stories.

The objective was to identify executed statements,
untested statements and partially covered branches
within the individual implementation modules.

## 2. Tools and Technologies

- Python 3.13
- Python unittest
- Coverage.py
- Visual Studio Code
- SQLite
- Statement and branch coverage measurement

## 3. Coverage Execution Commands

```powershell
python -m pip install coverage

python -m coverage run --branch --source=implementation -m unittest test_sprint3 -v

python -m coverage report -m
```

## 4. Code Coverage Results

| User Story | Statements | Missed | Branches | Partial Branches | Coverage |
|---|---:|---:|---:|---:|---:|
| UR36 | 30 | 8 | 8 | 1 | 76% |
| UR38 | 35 | 11 | 18 | 3 | 74% |
| UR39 | 52 | 17 | 10 | 3 | 68% |
| **Total** | **117** | **36** | **36** | **7** | **72%** |

## 5. Individual Coverage Analysis

### UR36 – Require Authentication for Protected Actions

- Total statements: 30
- Executed statements: 22
- Missed statements: 8
- Total branches: 8
- Partial branches: 1
- Coverage: 76%
- Missing lines: 57–67

The existing tests verify valid, missing, invalid
and expired authentication tokens.

Additional testing is required to investigate
the remaining uncovered code.

### UR38 – Validate API Input

- Total statements: 35
- Executed statements: 24
- Missed statements: 11
- Total branches: 18
- Partial branches: 3
- Coverage: 74%
- Missing lines: 13, 19, 48–87

The existing tests verify valid inputs, missing
fields, incorrect data types and unsupported
field values.

Additional tests are required to cover remaining
validation conditions.

### UR39 – Keep Project Records Separate

- Total statements: 52
- Executed statements: 35
- Missed statements: 17
- Total branches: 10
- Partial branches: 3
- Coverage: 68%
- Missing lines: 84, 91, 118–148

The existing tests verify project-specific bug
retrieval, cross-project access restrictions
and comment isolation.

Additional testing is required to exercise
remaining execution paths.

## 6. Statement Coverage Calculation

Statement Coverage = Executed Statements /
Total Statements × 100

Statement Coverage = 81 / 117 × 100

Statement Coverage = 69.23%

The combined statement and branch coverage
reported by Coverage.py is 72%.

## 7. Overall Testing Summary

| Measurement | Result |
|---|---:|
| Previous automated tests executed | 20 |
| Tests passed | 20 |
| Tests failed | 0 |
| Test errors | 0 |
| Test pass rate | 100% |
| Total statements | 117 |
| Executed statements | 81 |
| Missed statements | 36 |
| Statement coverage | 69.23% |
| Combined coverage | 72% |

## 8. Coverage Improvement Plan

- Execute additional boundary value tests.
- Perform random-based testing.
- Exercise uncovered validation conditions.
- Investigate partially covered branches.
- Apply symbolic execution and concolic testing.
- Repeat coverage measurement after adding tests.
- Verify functionality within the integrated
  Flask application.

## 9. Supporting Evidence

- [UR36 Implementation](../implementation/UR36_Implementation.py)
- [UR38 Implementation](../implementation/UR38_Implementation.py)
- [UR39 Implementation](../implementation/UR39_Implementation.py)
- [Automated Test Script](../tests/test_sprint3.py)
- [Coverage Execution Output](SPRINT3_COVERAGE_RESULTS.txt)
- [Test Execution Results](SPRINT3_TEST_RESULTS.md)

## 10. Limitations

Coverage measurement was performed against the
individual standalone Python implementation modules.

The results do not represent coverage of the
complete integrated Flask application.

A 100% test pass rate does not indicate that
all statements and branches have been tested.

## 11. Conclusion

Code coverage measurement was successfully
performed for UR36, UR38 and UR39.

The overall combined coverage achieved was 72%.

UR36 achieved 76%, UR38 achieved 74% and
UR39 achieved 68% coverage.

The measurement identified uncovered statements
and partially covered branches that require
additional testing.

**Coverage Measurement Status: Completed**

**Coverage Improvement: Pending**
