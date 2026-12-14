# Sprint 3 – Test Results

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**Test execution date:** 14 December 2026
**Environment:** Python 3.13, `unittest`, Coverage.py 7.18

## 1. Summary

| Result | Count |
|---|---:|
| Tests executed | 60 |
| Passed | 60 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 2. Results by Technique

| Technique | Test file | Tests | Passed | Failed |
|---|---|---:|---:|---:|
| Black-box, specification-based | `tests/test_sprint3.py` | 31 | 31 | 0 |
| Black-box, random-based (650 generated cases) | `tests/test_random_sprint3.py` | 4 | 4 | 0 |
| White-box (path, condition, loop, state) | `tests/test_white_box_sprint3.py` | 23 | 23 | 0 |
| Symbolic execution and concolic testing | `tests/test_concolic_sprint3.py` | 2 | 2 | 0 |
| **Total** | | **60** | **60** | **0** |

## 3. Results by User Story

| User story | Specification-based | Random-based | White-box | Total | Passed | Failed |
|---|---:|---:|---:|---:|---:|---:|
| UR27 – Clear a bug assignment | 8 | 1 | 8 | 17 | 17 | 0 |
| UR28 – View bugs assigned to me | 6 | 1 | 3 | 10 | 10 | 0 |
| UR29 – Add a comment to a bug | 10 | 1 | 8 | 19 | 19 | 0 |
| UR30 – View bug comments | 7 | 1 | 4 | 12 | 12 | 0 |
| All four (concolic exploration) | – | – | – | 2 | 2 | 0 |
| **Total** | **31** | **4** | **23** | **60** | **60** | **0** |

## 4. Paths and Coverage

| Measure | Result |
|---|---|
| Feasible paths (symbolic execution) | 16 |
| Paths explored by concolic testing | 16 of 16 |
| Statement coverage, all tests | 45/45 (100%) |
| Branch coverage, all tests | 24/24 (100%) |

Coverage by technique is in `COVERAGE_REPORT.md`.

## 5. Failed Test Cases

None. All 60 tests passed. No defects were found in the Sprint 3 implementation. Two problems found in the concolic test tool itself while it was being built are described in `tests/CONCOLIC_TESTING.md`, Section 5.

## 6. Regression Check

My Sprint 1 and Sprint 2 suites, which share `is_project_member()` with the Sprint 3 code, were run again on 14 December 2026: Sprint 1 – 30 tests OK; Sprint 2 – 23 tests OK.

## 7. Evidence Files

- Full test output with coverage report: `SPRINT3_PYTHON_TEST_RUN.txt`
- Coverage by technique: `COVERAGE_BY_TECHNIQUE.txt`
- Concolic exploration output: `CONCOLIC_EXPLORATION_RUN.txt`
- Test case details: `../tests/SPRINT3_TEST_CASES.md`
