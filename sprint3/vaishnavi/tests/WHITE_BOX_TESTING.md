# Sprint 3 – White-Box Testing

**Contributor:** Vaishnavi Morsu  
**Module:** CO7095 – Software Measurement and QA  
**Project:** Software Bug Tracking and Reporting Tool  
**Assigned User Stories:** UR36, UR38, UR39

## 1. Objective

White-box testing examines the internal logic, conditions, branches and execution paths of the individual Sprint 3 implementation modules.

The objective is to verify correct functionality, input validation, authentication, error handling and project data isolation.

## 2. Testing Techniques

The following white-box testing techniques are considered:

- Statement coverage
- Branch coverage
- Decision testing
- Execution path testing
- Exception and error handling testing

Python unittest and Coverage.py are used for automated testing and coverage measurement.

## 3. UR36 – Require Authentication for Protected Actions

### Function Under Test

`validate_token()`

### Execution Paths

| Path | Condition | Expected Result |
|---|---|---|
| P1 | Valid token | 200 – Success |
| P2 | Missing token | 401 – Unauthorized |
| P3 | Invalid token | 401 – Unauthorized |
| P4 | Expired token | 401 – Unauthorized |

### Evaluation

The test cases exercise successful authentication and rejection of missing, invalid and expired tokens.

Previously measured module coverage: **100%**.

## 4. UR38 – Validate API Input

### Function Under Test

`validate_bug_input()`

### Execution Paths

| Path | Condition | Expected Result |
|---|---|---|
| P1 | Valid input | 200 – Success |
| P2 | Invalid JSON object | 400 – Bad Request |
| P3 | Missing title | 400 – Bad Request |
| P4 | Incorrect data type | 400 – Bad Request |
| P5 | Invalid severity | 400 – Bad Request |
| P6 | Invalid priority | 400 – Bad Request |
| P7 | Invalid environment type | 400 – Bad Request |

### Evaluation

The tests examine input validation decisions and rejection of incorrect data before further processing.

Previously measured module coverage: **92%**.

Uncovered lines identified: 13 and 19.

## 5. UR39 – Keep Project Records Separate

### Functions Under Test

- `list_project_bugs()`
- `get_bug()`
- `update_bug()`
- `add_comment()`

### Execution Paths

| Path | Condition | Expected Result |
|---|---|---|
| P1 | List Project A bugs | Only Project A records |
| P2 | List Project B bugs | Only Project B records |
| P3 | Retrieve bug from correct project | 200 – Success |
| P4 | Retrieve bug from another project | 404 – Not Found |
| P5 | Update bug from another project | 404 – Not Found |
| P6 | Add comment to correct project bug | Comment accepted |
| P7 | Retrieve nonexistent bug | 404 – Not Found |

### Evaluation

The test cases examine project-specific data retrieval, modification and rejection of cross-project operations.

Previously measured module coverage: **94%**.

Uncovered lines identified: 84 and 91.

## 6. Statement and Branch Coverage Results

The following results were recorded during the previous coverage execution using Coverage.py.

| Module | Statements | Missed Statements | Branches | Partial Branches | Combined Coverage |
|---|---:|---:|---:|---:|---:|
| UR36 | 30 | 0 | 8 | 0 | 100% |
| UR38 | 35 | 2 | 18 | 2 | 92% |
| UR39 | 52 | 2 | 10 | 2 | 94% |
| Total | 117 | 4 | 36 | 4 | 95% |

Statement coverage: 113 / 117 × 100 = 96.58%.

The overall combined statement and branch coverage reported by Coverage.py was 95%.

## 7. Additional Random-Based Testing

Seven random-based automated tests were executed successfully.

- Total tests: 7
- Passed: 7
- Failures: 0
- Errors: 0
- Pass rate: 100%

Combined coverage must be recalculated to determine whether the additional random-based tests improve the previous coverage result.

## 8. Supporting Evidence

- [Individual Python Tests](test_sprint3.py)
- [Random-Based Python Tests](test_random_sprint3.py)
- [Coverage Report](../results/COVERAGE_REPORT.md)
- [Coverage Execution Results](../results/SPRINT3_COVERAGE_RESULTS.txt)
- [Random-Based Test Results](../results/SPRINT3_RANDOM_TEST_RESULTS.txt)
- [Implementation Modules](../implementation/)

## 9. Related Issues

- #58 – S3-08: Implement Assigned User Stories
- #59 – S3-09: Test Assigned User Stories

## 10. Conclusion

White-box testing examines the internal execution paths of authentication, API input validation and project data isolation.

The individual implementation modules previously achieved 95% combined code coverage. UR36 achieved 100%, UR38 achieved 92%, and UR39 achieved 94%.

Further testing is required to exercise the remaining uncovered statements and branches. Full application integration verification remains pending.