# Sprint 3 – Concolic Testing

**Contributor:** Vaishnavi Morsu  
**Module:** CO7095 – Software Measurement and QA  
**Project:** Software Bug Tracking and Reporting Tool  
**User Stories:** UR36, UR38, UR39

## 1. Introduction

Concolic testing combines concrete execution and symbolic execution to explore different program paths and identify potential defects.

This document presents a manual concolic-style analysis using representative concrete inputs and alternative path conditions.

## 2. Objectives

- Examine different execution paths.
- Identify alternative input conditions.
- Evaluate authentication and input validation.
- Examine project data isolation.
- Improve test coverage.

## 3. UR36 – Require Authentication for Protected Actions

| Concrete Input | Alternative Condition | Expected Result |
|---|---|---|
| valid-token | Token is valid | 200 |
| wrong-token | Token is unrecognised | 401 |
| expired-token | Token has expired | 401 |
| None | Token is missing | 401 |

The alternative conditions examine both successful and unsuccessful authentication paths.

## 4. UR38 – Validate API Input

| Concrete Input | Alternative Condition | Expected Result |
|---|---|---|
| Valid bug data | All validation conditions satisfied | 200 |
| Missing title | Required field absent | 400 |
| Title = 123 | Incorrect data type | 400 |
| Severity = unknown | Invalid severity | 400 |
| Priority = unknown | Invalid priority | 400 |
| Environment = 123 | Incorrect environment type | 400 |

The input variations examine whether the validation module correctly handles valid and invalid data.

## 5. UR39 – Keep Project Records Separate

| Concrete Input | Alternative Condition | Expected Result |
|---|---|---|
| Project 1, Bug 1 | Matching project | 200 |
| Project 1, Bug 2 | Different project | 404 |
| Project 2, Bug 2 | Matching project | 200 |
| Project 1, Bug 9999 | Bug does not exist | 404 |

These scenarios examine project-specific record retrieval and rejection of cross-project access.

## 6. Code Coverage Evidence

| User Story | Recorded Coverage |
|---|---:|
| UR36 | 100% |
| UR38 | 92% |
| UR39 | 94% |
| **Overall** | **95%** |

These percentages were recorded during the earlier automated coverage measurement of the individual implementation modules.

## 7. Supporting Evidence

- [Individual Test Cases](SPRINT3_TEST_CASES.md)
- [Python Test Implementation](test_sprint3.py)
- [Random-Based Testing](test_random_sprint3.py)
- [Symbolic Execution](SYMBOLIC_EXECUTION.md)
- [White-Box Testing](WHITE_BOX_TESTING.md)
- [Coverage Report](../results/COVERAGE_REPORT.md)
- [Coverage Execution Results](../results/SPRINT3_COVERAGE_RESULTS.txt)
- [Random Test Results](../results/SPRINT3_RANDOM_TEST_RESULTS.txt)

## 8. Conclusion

Manual concolic-style analysis demonstrates how concrete inputs and alternative path conditions can be used to design tests for authentication, input validation and project data isolation.

The individual implementation modules previously achieved 95% overall code coverage. Automated concolic execution using a constraint solver and full application integration testing remain unverified.