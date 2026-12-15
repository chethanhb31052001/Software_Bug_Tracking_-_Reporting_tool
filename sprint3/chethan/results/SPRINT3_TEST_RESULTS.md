# Sprint 3 â€“ Individual Test Results

- **Student:** Chethan
- **Project:** Software Bug Tracking and Reporting Tool
- **Sprint:** Sprint 3
- **Latest Combined Test Date:** 15 December 2026
- **Test Framework:** Python `unittest`
- **Coverage Tool:** Coverage.py
- **Database:** SQLite in-memory test databases

## 1. Test Objective

This document records the individual Sprint 3 testing and verification results for the following user requirements implemented by Chethan:

- UR13 â€“ Remove Project Member
- UR32 â€“ Filter Bugs by Status
- UR37 â€“ Restrict Project Data to Members

The testing activities include specification-based black-box testing, random-based black-box testing, white-box testing, manual symbolic execution analysis, concrete concolic-style exploration and statement and branch coverage measurement.

## 2. Testing Approach and Evidence

The individual tests and supporting evidence are organised under:

`sprint3/chethan/tests/`

| Testing technique | Evidence |
|---|---|
| Specification-based black-box testing | `test_sprint3.py` |
| Random-based black-box testing â€“ UR32 | `test_sprint3_random.py` |
| Random-based black-box testing â€“ UR13 | `test_sprint3_random_ur13.py` |
| Random-based black-box testing â€“ UR37 | `test_sprint3_random_ur37.py` |
| White-box testing â€“ UR32 | `test_white_box_ur32.py` |
| White-box testing â€“ UR13 | `test_white_box_ur13.py` |
| White-box testing â€“ UR37 | `test_white_box_ur37.py` |
| Symbolic analysis | `SYMBOLIC_EXECUTION_UR13.md`, `SYMBOLIC_EXECUTION_UR32.md`, `SYMBOLIC_EXECUTION_UR37.md` |
| Concolic-style exploration | `concolic_ur13.py`, `concolic_ur32.py`, `concolic_ur37.py` |
| Concolic evidence | `CONCOLIC_TESTING_UR13.md`, `CONCOLIC_TESTING_UR32.md`, `CONCOLIC_TESTING_UR37.md` |

## 3. Specification-Based Black-Box Test Results

The original individual specification-based test suite contains 19 test methods.

| Requirement | Test class | Tests executed | Result |
|---|---|---:|---|
| UR13 â€“ Remove Project Member | `TestProjectMemberManagement` | 7 | Passed |
| UR32 â€“ Filter Bugs by Status | `TestBugStatusFilter` | 5 | Passed |
| UR37 â€“ Restrict Project Data to Members | `TestProjectAccessControl` | 7 | Passed |
| **Total** | | **19** | **Passed** |

Execution command:

```powershell
python -m unittest sprint3.chethan.tests.test_sprint3 -v
```

All 19 tests passed.

## 4. Random-Based Black-Box Testing

Random-based testing was performed separately for each assigned requirement.

| Requirement | Test methods | Random scenarios / inputs |
|---|---:|---|
| UR13 | 2 | 40 |
| UR32 | 2 | 20 project/status combinations and 5 invalid status values |
| UR37 | 3 | 80 |
| **Total** | **7** | **At least 145 scenario/input checks** |

The UR32 tests use deterministic random generation with seed 42.

The UR13 tests exercise eligible member-removal scenarios and removal attempts involving members with open assigned bugs.

The UR37 tests exercise member access, non-member denial and nonexistent-project responses.

All seven random-based test methods passed.

## 5. White-Box Test Results

| Requirement | White-box test methods | Result |
|---|---:|---|
| UR13 | 8 | All passed |
| UR32 | 4 | All passed |
| UR37 | 7 | All passed |
| **Total** | **19** | **All passed** |

The white-box tests exercise the implementation's decision outcomes, including validation, database query results, access-control checks, project isolation and successful or rejected member removal.

## 6. Combined Test Execution

The complete individual test suite combines:

| Test category | Test methods |
|---|---:|
| Specification-based black-box | 19 |
| Random-based black-box | 7 |
| White-box | 19 |
| **Total** | **45** |

Combined execution command:

```powershell
python -m unittest `
sprint3.chethan.tests.test_sprint3 `
sprint3.chethan.tests.test_sprint3_random `
sprint3.chethan.tests.test_sprint3_random_ur13 `
sprint3.chethan.tests.test_sprint3_random_ur37 `
sprint3.chethan.tests.test_white_box_ur32 `
sprint3.chethan.tests.test_white_box_ur13 `
sprint3.chethan.tests.test_white_box_ur37 -v
```

**Latest combined execution result:**

```text
Ran 45 tests in 0.025s

OK
```

The latest coverage-instrumented execution also completed successfully:

```text
Ran 45 tests in 0.036s

OK
```

| Metric | Result |
|---|---:|
| Total test methods | 45 |
| Passed | 45 |
| Failed | 0 |
| Errors | 0 |
| Overall result | PASS |

## 7. Symbolic Execution Analysis

Manual symbolic analysis was documented separately for UR13, UR32 and UR37.

The analysis identifies the relevant symbolic inputs, conditional outcomes, path conditions and representative concrete test inputs for each implementation.

The documents are:

- `SYMBOLIC_EXECUTION_UR13.md`
- `SYMBOLIC_EXECUTION_UR32.md`
- `SYMBOLIC_EXECUTION_UR37.md`

The analysis was performed manually from the implementation's control flow. No automated symbolic execution engine or constraint solver was used.

## 8. Concolic-Style Exploration Results

Concrete inputs were executed against the individual implementations using separate exploration scripts.

| Requirement | Concrete executions / checks | Result |
|---|---:|---|
| UR13 | 7 | All expected results observed |
| UR32 | 3 | All expected results observed |
| UR37 | 8 | All expected results observed |
| **Total** | **18** | **All expected results observed** |

The scripts and corresponding evidence documents are retained under `sprint3/chethan/tests/`.

These exercises use manually derived path conditions and concrete execution results. They are described as concolic-style exploration and are not claimed to be automated solver-based concolic execution.

## 9. Statement and Branch Coverage

Coverage was measured using Coverage.py with branch measurement enabled.

Execution command:

```powershell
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

```powershell
python -m coverage report -m
```

### Measured coverage

| Implementation module | Statements | Missed | Branches | Partial branches | Coverage |
|---|---:|---:|---:|---:|---:|
| `bug_status_filter.py` â€“ UR32 | 6 | 0 | 2 | 0 | 100% |
| `project_access_control.py` â€“ UR37 | 10 | 0 | 4 | 0 | 100% |
| `project_member_management.py` â€“ UR13 | 17 | 0 | 10 | 0 | 100% |
| **Total** | **33** | **0** | **16** | **0** | **100%** |

The results confirm that all measured statements and branch outcomes in the three specified implementation modules were covered.

This is statement and branch coverage, not exhaustive input coverage or proof of 100% path coverage. It does not represent coverage of the entire team's application.

Detailed evidence is retained in:

- `sprint3/chethan/results/COVERAGE_REPORT.md`
- `sprint3/chethan/results/COVERAGE_BY_TECHNIQUE.txt`

## 10. Scope and Attribution

These results relate to Chethan's individual implementation and testing of UR13, UR32 and UR37.

The 45 test methods belong to the individual Sprint 3 testing packages. The random scenario counts and concrete exploration executions are reported separately from the number of `unittest` methods.

The results must be distinguished from the team's shared Flask application test suite. Coverage was measured specifically for the three individual implementation modules under `sprint3/chethan/implementation/`.

## 11. Conclusion

The individual Sprint 3 testing activities for UR13, UR32 and UR37 were completed across specification-based black-box testing, random-based black-box testing and white-box testing.

All 45 combined test methods passed. Manual symbolic analysis and concrete concolic-style exploration evidence were prepared for all three requirements.

Coverage.py reported 100% statement coverage and 100% branch coverage across the three individual implementation modules, with 33 of 33 statements and 16 of 16 branch outcomes covered.

These results provide recorded individual implementation and testing evidence for Chethan's Sprint 3 contribution.
