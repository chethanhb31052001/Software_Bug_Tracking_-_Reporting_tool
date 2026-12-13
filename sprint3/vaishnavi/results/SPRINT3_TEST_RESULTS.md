# Sprint 3 – Final Test Execution Results

**Contributor:** Vaishnavi Morsu  
**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and QA  
**Testing Date:** 13 December 2026  
**Testing Framework:** Python unittest  
**Coverage Tool:** Coverage.py

## 1. Assigned User Stories

- UR36 – Require Authentication for Protected Actions
- UR38 – Validate API Input
- UR39 – Keep Project Records Separate

## 2. Testing Techniques

- Black-box testing
- White-box testing
- Symbolic execution analysis
- Concolic testing analysis
- Random-based testing
- Shared application testing
- Code coverage measurement

## 3. Random-Based Testing Results

| Measurement | Result |
|---|---:|
| Tests executed | 7 |
| Tests passed | 7 |
| Failures | 0 |
| Errors | 0 |
| Execution time | 0.008 seconds |
| Success rate | 100% |

## 4. Shared Application Testing Results

| Measurement | Result |
|---|---:|
| Tests executed | 50 |
| Tests passed | 50 |
| Failures | 0 |
| Errors | 0 |
| Execution time | 18.155 seconds |
| Success rate | 100% |

## 5. Final Code Coverage Results

| User Story | Statements | Missed | Coverage |
|---|---:|---:|---:|
| UR36 | 30 | 0 | 100% |
| UR38 | 35 | 0 | 100% |
| UR39 | 52 | 2 | 96% |
| **Overall** | **117** | **2** | **98%** |

The individual implementation coverage improved from 95% to 98% following additional and random-based testing.

## 6. Defect Identification and Retesting

The initial random-based testing encountered assertion failures associated with project test data. The test setup was updated, and subsequent random-based testing successfully passed all seven tests.

A combined single-process execution encountered a closed SQLite database connection error. Separate test-suite executions were used to accumulate coverage measurements. The underlying database connection issue remains open for further investigation.

## 7. Supporting Evidence

### Testing Documentation

- [Sprint 3 Test Cases](../tests/SPRINT3_TEST_CASES.md)
- [Black-Box Testing](../tests/BLACK_BOX_TESTING.md)
- [White-Box Testing](../tests/WHITE_BOX_TESTING.md)
- [Symbolic Execution](../tests/SYMBOLIC_EXECUTION.md)
- [Concolic Testing](../tests/CONCOLIC_TESTING.md)
- [Integration Testing](../tests/INTEGRATION_TESTING.md)

### Python Test Files

- [Individual Python Tests](../tests/test_sprint3.py)
- [Additional Python Tests](../tests/test_additional_sprint3.py)
- [Random-Based Python Tests](../tests/test_random_sprint3.py)

### Execution Results

- [Individual Test Execution](SPRINT3_PYTHON_TEST_RUN.txt)
- [Random-Based Test Results](SPRINT3_RANDOM_TEST_RESULTS.txt)
- [Shared Application Test Results](SPRINT3_INTEGRATION_RESULTS.txt)
- [Code Coverage Results](SPRINT3_COVERAGE_RESULTS.txt)
- [Final Coverage Report](COVERAGE_REPORT.md)

## 8. Conclusion

The Sprint 3 testing activities produced supporting evidence for authentication, API input validation and project data isolation.

All seven random-based tests and all 50 shared application tests passed. The individual implementation modules achieved 98% statement coverage.

The results demonstrate extensive testing of the assigned functionality. However, two implementation statements remain uncovered, and the single-process database connection issue requires further investigation.
