# Consolidated Test Coverage Evidence – Kalyan

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Related issue:** S2-19 Consolidate Test Coverage and Testing Evidence
**Execution date:** 9 December 2026
**Tools:** Python `unittest`, Coverage.py (statement and branch coverage)

## 1. Scope

This document consolidates the test and coverage evidence for my Sprint 1 and Sprint 2 user stories:

- Sprint 1: UR14, UR18, UR20, UR21, UR22
- Sprint 2: UR23, UR24, UR25, UR26

## 2. Individual Test Execution

**Command:**

```powershell
python -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2 -v
```

| Test suite | Tests | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| Sprint 1 (`test_sprint1.py`) | 30 | 30 | 0 | 0 |
| Sprint 2 (`test_sprint2.py`) | 23 | 23 | 0 | 0 |
| **Total** | **53** | **53** | **0** | **0** |

## 3. Individual Coverage

**Command:**

```powershell
python -m coverage run --branch --source=sprint1/kalyan/implementation,sprint2/kalyan/implementation -m unittest sprint1.kalyan.tests.test_sprint1 sprint2.kalyan.tests.test_sprint2
python -m coverage report -m
```

**Result:**

```text
Name                                                   Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------------------------------------
sprint1/kalyan/implementation/__init__.py                  0      0      0      0   100%
sprint1/kalyan/implementation/bug_editing.py              33      0     20      0   100%
sprint1/kalyan/implementation/bug_reporting.py            36      0     16      0   100%
sprint1/kalyan/implementation/bug_viewing.py              13      0      6      0   100%
sprint2/kalyan/implementation/__init__.py                  0      0      0      0   100%
sprint2/kalyan/implementation/bug_assignment.py           19      0     12      0   100%
sprint2/kalyan/implementation/bug_workflow.py             23      0     10      0   100%
sprint2/kalyan/implementation/duplicate_detection.py      15      0      8      0   100%
--------------------------------------------------------------------------------------------------
TOTAL                                                    139      0     72      0   100%
```

All 139 statements and all 72 branches in my individual modules are executed by the tests. The first measurement was 95%; five uncovered lines (non-dictionary input, blank description, unsupported priority on submission, blank duplicate title, non-dictionary assignment data) were found and a test was added for each.

## 4. Requirement-to-Test Traceability

| Requirement | Tests | Result | Status |
|---|---:|---|---|
| UR14 – Submit a bug report | 8 | 8 passed | Covered |
| UR18 – Set bug severity | 5 | 5 passed | Covered |
| UR20 – View project bugs | 4 | 4 passed | Covered |
| UR21 – View a bug report | 4 | 4 passed | Covered |
| UR22 – Edit a bug report | 9 | 9 passed | Covered |
| UR23 – Prevent duplicate open bug reports | 8 | 8 passed | Covered |
| UR24 – Change a bug's status | 5 | 5 passed | Covered |
| UR25 – Record status history | 3 | 3 passed | Covered |
| UR26 – Assign a bug to a project member | 7 | 7 passed | Covered |
| **Total** | **53** | **53 passed** | |

Test-by-test details are in `sprint1/kalyan/tests/SPRINT1_TEST_CASES.md` and `sprint2/kalyan/tests/SPRINT2_TEST_CASES.md`.

## 5. Shared Flask Application Coverage for My Routes

The shared `test_main.py` suite was run with Coverage.py on 9 December 2026: 49 tests passed and statement coverage of the shared `main.py` was 95% (701 of 735 statements).

The shared suite did **not** reach these lines in the routes for my stories. Each condition is now tested in my individual suites:

| Shared route | Story | Condition not reached by the shared suite | Individual test that covers it |
|---|---|---|---|
| `list_project_bugs` | UR20 | Non-member request (403) | `test_non_member_cannot_list_project_bugs` |
| `get_bug` | UR21 | Non-member request (403) | `test_non_member_cannot_view_bug_details` |
| `get_bug` | UR21 | Missing bug (404) | `test_missing_bug_returns_not_found` |
| `edit_bug` | UR22 | Non-member request (403) | `test_non_member_cannot_edit_bug` |
| `edit_bug` | UR22 | Missing bug (404) | `test_missing_bug_returns_not_found` |
| `update_bug_status` | UR24 | Data that is not a dictionary (400) | `test_non_dictionary_data_is_rejected` |
| `update_bug_status` | UR24 | Non-member request (403) | `test_non_member_cannot_change_status` |
| `assign_bug` | UR26 | Data that is not a dictionary (400) | `test_non_dictionary_data_is_rejected` |
| `assign_bug` | UR26 | Invalid assignee ID type (400) | `test_invalid_assignee_id_types_are_rejected` |
| `assign_bug` | UR26 | Non-member request (403) | `test_non_member_cannot_assign_bug` |
| `assign_bug` | UR26 | Missing bug (404) | `test_missing_bug_returns_not_found` |

## 6. Defects

| ID | Story | Description | Status |
|---|---|---|---|
| DEF-01 | UR14 | Shared `create_bug()` returned HTTP 500 for non-text optional fields | Fixed in individual module; fix recommended for the shared route |

## 7. Notes

- Coverage is **statement and branch** coverage, not full path coverage.
- The individual and shared runs are separate executions and are reported separately.
