# Final Testing Evidence – Kalyan (Sprints 1 to 3)

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Related issue:** S3-15 Consolidate Final Test Coverage and Testing Evidence (#65) – group issue
**Run date:** 14 December 2026 (repository `main` at commit `c7b5521`)
**Recorded output:** `FINAL_TEST_AND_COVERAGE_RUN.txt` (this folder)

## 1. Purpose

This is my contribution to #65: one place that brings together all my testing evidence for my 13 user stories across the three sprints, so that the team can include it in the final consolidated evidence with my contribution identifiable.

| Sprint | User stories | Implementation | Tests |
|---|---|---|---|
| 1 | UR14, UR18, UR20, UR21, UR22 | `sprint1/kalyan/implementation/` | `sprint1/kalyan/tests/` |
| 2 | UR23, UR24, UR25, UR26 | `sprint2/kalyan/implementation/` | `sprint2/kalyan/tests/` |
| 3 | UR27, UR28, UR29, UR30 | `sprint3/kalyan/implementation/` | `sprint3/kalyan/tests/`, `sprint3/kalyan/integration/` |

## 2. Test Execution Results

| Suite | Technique | Tests | Passed | Failed |
|---|---|---:|---:|---:|
| `sprint1/kalyan/tests/test_sprint1.py` | Black-box specification-based, plus white-box coverage-driven tests | 30 | 30 | 0 |
| `sprint2/kalyan/tests/test_sprint2.py` | Black-box specification-based, plus white-box coverage-driven tests | 23 | 23 | 0 |
| `sprint3/kalyan/tests/test_sprint3.py` | Black-box specification-based (equivalence partitioning, boundary values) | 31 | 31 | 0 |
| `sprint3/kalyan/tests/test_random_sprint3.py` | Black-box random-based (seed 2026, 650 generated cases) | 4 | 4 | 0 |
| `sprint3/kalyan/tests/test_white_box_sprint3.py` | White-box (path, condition, loop, state) | 23 | 23 | 0 |
| `sprint3/kalyan/tests/test_concolic_sprint3.py` | Symbolic execution and concolic testing | 2 | 2 | 0 |
| `sprint3/kalyan/integration/test_integration_sprint1_to_3.py` | Integration across my Sprint 1–3 modules | 7 | 7 | 0 |
| **Subtotal (my modules)** | | **120** | **120** | **0** |
| `sprint3/kalyan/integration/test_shared_app_ur27_ur30.py` | Integration through the shared Flask app | 13 | 13 | 0 |
| **Total** | | **133** | **133** | **0** |

In the run of 14 December recorded in `FINAL_TEST_AND_COVERAGE_RUN.txt`, one shared-app test was an expected failure because of defect INT-01 in the shared `main.py`. INT-01 has since been fixed, and all 13 now pass (`sprint3/kalyan/integration/DEFECT_FIX_REGRESSION_RUN.txt`).

## 3. Evidence by Testing Technique

### 3.1 Black-box: specification-based

- **Sprints 1 and 2:** 53 unit tests derived from the acceptance criteria of UR14–UR26, using valid inputs and invalid inputs (blank or non-text fields, unsupported severity, priority and status values, non-members, missing bugs, duplicates). Test cases: `sprint1/kalyan/tests/SPRINT1_TEST_CASES.md`, `sprint2/kalyan/tests/SPRINT2_TEST_CASES.md`.
- **Sprint 3:** 31 tests using equivalence partitioning and boundary value analysis for UR27–UR30. Partitions and boundaries: `sprint3/kalyan/tests/BLACK_BOX_TESTING.md`; test cases: `sprint3/kalyan/tests/SPRINT3_TEST_CASES.md`.

### 3.2 Black-box: random-based

- **Sprint 3:** 4 tests generating 650 cases with a fixed seed, each checked against an independent oracle written from the acceptance criteria. Details and the outcomes reached: `sprint3/kalyan/tests/BLACK_BOX_TESTING.md`, Section 4.
- Not used in Sprints 1 and 2.

### 3.3 White-box

- **Sprints 1 and 2:** coverage-driven testing. The first measurement was 95%; five uncovered lines were found and one test was added for each, giving 100% statement and branch coverage (`sprint2/kalyan/coverage/TEST_COVERAGE_EVIDENCE.md`).
- **Sprint 3:** 23 path-based tests: one per independent path (16 paths), both conditions of the compound decision in `add_bug_comment`, zero and many loop iterations, database state on error paths, and parameterised SQL (`sprint3/kalyan/tests/WHITE_BOX_TESTING.md`).

### 3.4 Symbolic execution and concolic testing

- **Sprint 3:** path conditions for all 16 paths of the four Sprint 3 functions (`sprint3/kalyan/tests/SYMBOLIC_EXECUTION.md`), and an automated concolic explorer that runs each function with concrete inputs, records the branches taken, negates them to generate new inputs and explores all 16 feasible paths (`sprint3/kalyan/tests/CONCOLIC_TESTING.md`, `sprint3/kalyan/results/CONCOLIC_EXPLORATION_RUN.txt`).
- Not applied to the Sprint 1 and 2 functions.

### 3.5 Integration and regression

- 7 workflow tests across my Sprint 1–3 modules, and 13 tests of UR27–UR30 through the shared Flask routes.
- Regression of every suite in the repository: 344 run, 341 pass before the defect fixes (the 3 errors were INT-02); after the fixes, 371 run and 371 pass; after Chethan's Sprint 3 work was merged, 416 run and 416 pass (`sprint3/kalyan/integration/FINAL_REGRESSION_RUN.txt`).
- Details: `sprint3/kalyan/integration/INTEGRATION_AND_REGRESSION_TESTING.md`.

## 4. Coverage

### 4.1 Combined coverage of all my implementation modules

Measured with Coverage.py 7.18 (statement and branch) over `sprint1/kalyan/implementation`, `sprint2/kalyan/implementation` and `sprint3/kalyan/implementation`, running all 120 tests in Section 2 (subtotal).

| Module | Statements | Missed | Branches | Partial | Coverage |
|---|---:|---:|---:|---:|---:|
| `sprint1/.../bug_editing.py` | 33 | 0 | 20 | 0 | 100% |
| `sprint1/.../bug_reporting.py` | 36 | 0 | 16 | 0 | 100% |
| `sprint1/.../bug_viewing.py` | 13 | 0 | 6 | 0 | 100% |
| `sprint2/.../bug_assignment.py` | 19 | 0 | 12 | 0 | 100% |
| `sprint2/.../bug_workflow.py` | 23 | 0 | 10 | 0 | 100% |
| `sprint2/.../duplicate_detection.py` | 15 | 0 | 8 | 0 | 100% |
| `sprint3/.../assignment_tracking.py` | 21 | 0 | 12 | 0 | 100% |
| `sprint3/.../bug_comments.py` | 24 | 0 | 12 | 0 | 100% |
| **Total** | **184** | **0** | **96** | **0** | **100%** |

### 4.2 Coverage by technique

| Technique | Code measured | Statements | Branches |
|---|---|---:|---:|
| Sprint 1 + 2 unit tests (specification-based + coverage-driven) | Sprint 1–2 modules | 139/139 (100%) | 72/72 (100%) |
| Sprint 3 specification-based | Sprint 3 modules | 45/45 (100%) | 24/24 (100%) |
| Sprint 3 random-based | Sprint 3 modules | 42/45 (93.3%) | 21/24 (87.5%) |
| Sprint 3 white-box | Sprint 3 modules | 45/45 (100%) | 24/24 (100%) |
| Sprint 3 concolic (16 generated inputs replayed) | Sprint 3 modules | 45/45 (100%) | 24/24 (100%) |
| Integration tests alone | Sprint 1–3 modules | 158/184 (85.9%) | 68/96 (70.8%) |
| **All tests combined** | **Sprint 1–3 modules** | **184/184 (100%)** | **96/96 (100%)** |

Sources: `sprint2/kalyan/coverage/TEST_COVERAGE_EVIDENCE.md`, `sprint3/kalyan/results/COVERAGE_BY_TECHNIQUE.txt` and `FINAL_TEST_AND_COVERAGE_RUN.txt`. Integration tests are not designed to reach every error branch (the unit tests do that), so their lower figure is expected.

## 5. Defects Found Through My Testing

| ID | Found by | Where | Status |
|---|---|---|---|
| DEF-01 | Sprint 1 unit testing (UR14) | Shared `create_bug()` route: non-text optional fields (list, object, `null`) cause HTTP 500 | Handled in my Sprint 1 module (400, test `test_non_text_optional_fields_are_rejected`); now also fixed in the shared `main.py` |
| INT-01 | Sprint 3 integration testing | Shared `main.py`: an empty request clears a bug's assignee | Fixed in `main.py`; regression tests in `tests/test_defect_fixes.py` |
| INT-02, INT-03 | Sprint 3 regression testing | Another member's Sprint 3 test files | Fixed; all 30 of her Sprint 3 tests pass together |
| Explorer issues | Building the concolic explorer | My test tool (branch detection for a multi-line `return`; tracer not restored) | Fixed before submission (`sprint3/kalyan/tests/CONCOLIC_TESTING.md`, Section 5) |

No defects remain open in my implementation modules.

## 6. How to Reproduce

From the repository root:

```bash
python -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3 sprint3.kalyan.integration.test_integration_sprint1_to_3

python -m coverage run --branch --source=sprint1/kalyan/implementation,sprint2/kalyan/implementation,sprint3/kalyan/implementation -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3 sprint3.kalyan.integration.test_integration_sprint1_to_3
python -m coverage report -m
```
