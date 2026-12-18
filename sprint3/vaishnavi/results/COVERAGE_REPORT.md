# Sprint 3 – Code Coverage Report

**Contributor:** Vaishnavi Morsu  
**Project:** Software Bug Tracking and Reporting Tool  
**Testing Framework:** Python unittest  
**Coverage Tool:** Coverage.py  
**Execution Date:** 13 December 2026

## 1. Objective

The objective of code coverage testing is to measure the proportion of implementation statements executed during automated testing of the assigned Sprint 3 user stories.

## 2. Assigned User Stories

- UR36 – Require Authentication for Protected Actions
- UR38 – Validate API Input
- UR39 – Keep Project Records Separate

## 3. Code Coverage Results

| User Story | Statements | Missed | Coverage |
|---|---:|---:|---:|
| UR36 | 30 | 0 | 100% |
| UR38 | 35 | 0 | 100% |
| UR39 | 52 | 2 | 96% |
| **Total** | **117** | **2** | **98%** |

## 4. Testing Results

- Random-based testing: 7 tests passed.
- Shared application testing: 50 tests passed.
- Shared application execution time: 18.155 seconds.
- Overall individual statement coverage: 98%.
- Total covered statements: 115 out of 117.
- Uncovered lines: 84 and 91 in UR39_Implementation.py.

## 5. Coverage Improvement

The overall statement coverage improved from 95% to 98% following additional and random-based testing.

## 6. Testing Limitations

Coverage measurements were accumulated through separate test-suite executions using the coverage append option.

An earlier single-process execution encountered a closed SQLite database connection error. This issue remains unresolved and requires further investigation.

The coverage percentage applies to the individual implementation modules rather than the entire application.

## 7. Supporting Evidence

- [Coverage Execution Results](SPRINT3_COVERAGE_RESULTS.txt)
- [Random-Based Testing Results](SPRINT3_RANDOM_TEST_RESULTS.txt)
- [Integration Testing Results](SPRINT3_INTEGRATION_RESULTS.txt)
- [Individual Python Tests](../tests/test_sprint3.py)
- [Additional Python Tests](../tests/test_additional_sprint3.py)
- [Random-Based Python Tests](../tests/test_random_sprint3.py)
- [White-Box Testing](../tests/WHITE_BOX_TESTING.md)
- [Black-Box Testing](../tests/BLACK_BOX_TESTING.md)
- [Symbolic Execution](../tests/SYMBOLIC_EXECUTION.md)
- [Concolic Testing](../tests/CONCOLIC_TESTING.md)

## 8. Conclusion

The individual Sprint 3 implementation modules achieved 98% statement coverage. UR36 and UR38 achieved 100% coverage, while UR39 achieved 96% coverage. The results demonstrate extensive execution of the implementation statements, with two statements remaining uncovered. Further investigation is required to resolve the shared database connection issue.
