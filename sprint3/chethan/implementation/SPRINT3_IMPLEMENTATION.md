# Sprint 3 â€“ Individual Implementation Report

- **Student:** Chethan
- **Project:** Software Bug Tracking and Reporting Tool
- **Sprint:** Sprint 3
- **Sprint Period:** 15 December 2026 â€“ 3 January 2027
- **Assigned User Stories:** UR13, UR32 and UR37

---

## 1. Introduction

This document records my individual Sprint 3 implementation for the Software Bug Tracking and Reporting Tool. My assigned work covers three user requirements:

- **UR13 â€“ Remove Project Member**
- **UR32 â€“ Filter Bugs by Status**
- **UR37 â€“ Restrict Project Data to Members**

I implemented the functionality in three separate Python modules and prepared individual testing and verification evidence for the implemented behaviour.

The implementation uses Python functions and SQLite database queries. Each requirement has a clearly identifiable implementation module, individual tests and supporting documentation.

## 2. Implementation Structure

My individual Sprint 3 implementation is organised as follows:

```text
sprint3/
â””â”€â”€ chethan/
    â”œâ”€â”€ implementation/
    â”‚   â”œâ”€â”€ project_member_management.py
    â”‚   â”œâ”€â”€ bug_status_filter.py
    â”‚   â”œâ”€â”€ project_access_control.py
    â”‚   â”œâ”€â”€ UR13_REMOVE_PROJECT_MEMBER.md
    â”‚   â”œâ”€â”€ UR32_FILTER_BUGS_BY_STATUS.md
    â”‚   â”œâ”€â”€ UR37_RESTRICT_PROJECT_DATA_TO_MEMBERS.md
    â”‚   â””â”€â”€ SPRINT3_IMPLEMENTATION.md
    â”œâ”€â”€ tests/
    â”‚   â”œâ”€â”€ test_sprint3.py
    â”‚   â”œâ”€â”€ test_sprint3_random.py
    â”‚   â”œâ”€â”€ test_sprint3_random_ur13.py
    â”‚   â”œâ”€â”€ test_sprint3_random_ur37.py
    â”‚   â”œâ”€â”€ test_white_box_ur13.py
    â”‚   â”œâ”€â”€ test_white_box_ur32.py
    â”‚   â”œâ”€â”€ test_white_box_ur37.py
    â”‚   â”œâ”€â”€ SYMBOLIC_EXECUTION_UR13.md
    â”‚   â”œâ”€â”€ SYMBOLIC_EXECUTION_UR32.md
    â”‚   â”œâ”€â”€ SYMBOLIC_EXECUTION_UR37.md
    â”‚   â”œâ”€â”€ CONCOLIC_TESTING_UR13.md
    â”‚   â”œâ”€â”€ CONCOLIC_TESTING_UR32.md
    â”‚   â”œâ”€â”€ CONCOLIC_TESTING_UR37.md
    â”‚   â”œâ”€â”€ concolic_ur13.py
    â”‚   â”œâ”€â”€ concolic_ur32.py
    â”‚   â”œâ”€â”€ concolic_ur37.py
    â”‚   â””â”€â”€ SPRINT3_TEST_CASES.md
    â”œâ”€â”€ results/
    â”‚   â”œâ”€â”€ SPRINT3_PYTHON_TEST_RUN.txt
    â”‚   â”œâ”€â”€ SPRINT3_TEST_RESULTS.md
    â”‚   â”œâ”€â”€ COVERAGE_REPORT.md
    â”‚   â””â”€â”€ COVERAGE_BY_TECHNIQUE.txt
    â””â”€â”€ contributions/
        â””â”€â”€ SPRINT3_CONTRIBUTIONS.md
```

Each Python implementation module contains functionality for one assigned user requirement. The associated tests and evidence documents are maintained separately.

## 3. UR13 â€“ Remove Project Member

**Implementation file:** `project_member_management.py`

**Function:** `remove_project_member(connection, project_id, requester_id, user_id)`

This requirement implements the removal of a member from a project, subject to project ownership and assignment restrictions.

The function performs the following checks:

1. Checks whether the requested project exists. If it does not exist, it returns HTTP-style status code `404`.
2. Checks whether the requester is the project creator. If not, it returns `403`.
3. Prevents the project creator from removing themselves, returning `400`.
4. Checks whether the target user is a member of the project. If not, it returns `404`.
5. Checks whether the target member has bugs assigned to them in the project whose status is not `resolved` or `closed`.
6. If open assigned bugs exist, removal is blocked and the function returns `409`.
7. If all checks pass, the member's record is deleted from `project_members`, the transaction is committed, and a success response is returned with status code `200`.

The database queries use parameterised SQL statements. This avoids directly inserting user-supplied values into SQL query strings.

**Individual verification:** Seven specification-based tests and eight white-box tests cover successful removal, creator permissions, self-removal prevention, non-member handling, open assigned bugs, resolved and closed bugs, and nonexistent projects.

Two additional random-based test methods exercise 40 generated scenarios: 20 eligible removal cases and 20 cases involving members with open assigned bugs.

## 4. UR32 â€“ Filter Bugs by Status

**Implementation file:** `bug_status_filter.py`

**Function:** `filter_bugs_by_status(connection, project_id, status)`

This requirement implements filtering of bugs by their current status within a specified project.

The implementation defines the following valid statuses:

- `new`
- `in_progress`
- `resolved`
- `closed`

The function first validates the supplied status. An invalid status is rejected with an error response and status code `400`.

For a valid status, the function executes a parameterised SQL query that filters records using both `project_id` and `status`. Results are ordered by bug ID and converted into dictionaries before being returned.

A valid filter with no matching bugs returns an empty list rather than an error.

**Individual verification:** Five specification-based tests and four white-box tests cover valid status filtering, selection of only the requested status, invalid status rejection, empty results and isolation between projects.

Two additional random-based test methods use deterministic random generation with seed `42`. They exercise 20 project/status combinations across five projects and four valid statuses, together with five invalid status inputs.

## 5. UR37 â€“ Restrict Project Data to Members

**Implementation file:** `project_access_control.py`

**Functions:**

- `is_project_member(connection, project_id, user_id)`
- `check_project_membership(connection, project_id, user_id)`

This requirement implements reusable project membership checks to determine whether a user belongs to a particular project.

The `is_project_member()` function queries the `project_members` table using the project ID and user ID. It returns `True` when a matching membership record exists and `False` otherwise.

The `check_project_membership()` function performs the following checks:

1. Checks whether the project exists. If it does not, it returns `404`.
2. Checks whether the specified user is a member of the project. If not, it returns `403`.
3. If membership is confirmed, it returns an access-granted response with status code `200`.

The checks use parameterised SQL queries and ensure that membership is verified against the specific project and user combination.

**Individual verification:** Seven specification-based tests and seven white-box tests cover member recognition, non-member rejection, access approval, access denial, nonexistent projects, membership isolation between projects and creator access when the creator has a membership record.

Three additional random-based test methods exercise 80 scenarios: 30 member-access cases, 30 non-member cases and 20 nonexistent-project cases.

**Implementation scope:** These functions and their unit tests verify the individual membership-checking logic. The shared Flask application's route-level integration is a separate application integration activity and is not claimed as completed by these helper-level tests.

## 6. Individual Testing

I prepared an individual Sprint 3 testing package covering all three assigned user requirements.

The testing activities include:

1. Specification-based black-box testing.
2. Random-based black-box testing.
3. White-box testing.
4. Manual symbolic execution analysis.
5. Concrete-input concolic-style exploration.

The tests use Python's built-in `unittest` framework and SQLite in-memory databases.

### 6.1 Test distribution

| Requirement | Specification-based | Random-based | White-box | Total |
|---|---:|---:|---:|---:|
| UR13 | 7 | 2 | 8 | 17 |
| UR32 | 5 | 2 | 4 | 11 |
| UR37 | 7 | 3 | 7 | 17 |
| **Total** | **19** | **7** | **19** | **45** |

### 6.2 Combined execution

The combined individual test suite is executed using:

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

The latest verified normal execution completed with:

- Total test methods: 45
- Passed: 45
- Failed: 0
- Errors: 0
- Execution time: 0.025 seconds

The latest coverage-instrumented execution also completed successfully:

- Total test methods: 45
- Passed: 45
- Failed: 0
- Errors: 0
- Execution time: 0.036 seconds

### 6.3 Coverage verification

Coverage.py was executed with branch measurement enabled against the three individual implementation modules.

| Implementation module | Statements | Missed statements | Branches | Partial branches | Coverage |
|---|---:|---:|---:|---:|---:|
| `bug_status_filter.py` | 6 | 0 | 2 | 0 | 100% |
| `project_access_control.py` | 10 | 0 | 4 | 0 | 100% |
| `project_member_management.py` | 17 | 0 | 10 | 0 | 100% |
| **Total** | **33** | **0** | **16** | **0** | **100%** |

The combined report records 33 covered statements and 16 covered branch outcomes, with no missed statements or partial branches.

These figures apply only to the three individual implementation modules. They do not establish exhaustive input coverage, complete path coverage or coverage of the entire shared application.

### 6.4 Additional analysis

Manual symbolic execution analysis and concrete-input concolic-style exploration were prepared separately for UR13, UR32 and UR37.

The symbolic analysis documents identify relevant inputs, control-flow conditions, feasible outcomes and representative paths.

The concolic-style scripts execute concrete inputs and record observed branch decisions and results. Path conditions were derived manually; no automated symbolic execution engine or constraint solver was used.

The detailed test cases, execution logs, coverage report and additional analysis documents are maintained in the individual `tests/` and `results/` directories.

## 7. Database and Implementation Considerations

The individual implementation uses SQLite database connections supplied to the functions.

The implementation follows these practices:

- Parameterised SQL queries are used for database operations.
- Project membership is checked using both project and user identifiers.
- Project ownership is verified before member removal.
- Members with unresolved or otherwise open assigned bugs cannot be removed.
- Bug filtering validates the requested status before querying the database.
- The functions return structured response dictionaries with status codes to make their outcomes testable.

## 8. Individual Contribution

My individual Sprint 3 contribution consists of the implementation and testing of the following user requirements:

| User requirement | Implementation module | Specification-based tests | Random-based tests | White-box tests | Total test methods |
|---|---|---:|---:|---:|---:|
| UR13 â€“ Remove Project Member | `project_member_management.py` | 7 | 2 | 8 | 17 |
| UR32 â€“ Filter Bugs by Status | `bug_status_filter.py` | 5 | 2 | 4 | 11 |
| UR37 â€“ Restrict Project Data to Members | `project_access_control.py` | 7 | 3 | 7 | 17 |
| **Total** | **3 implementation modules** | **19** | **7** | **19** | **45** |

I also prepared:

- Individual requirement implementation documentation.
- Specification-based, random-based and white-box test cases.
- Manual symbolic execution analysis for all three requirements.
- Concrete-input concolic-style exploration scripts and evidence.
- Combined test execution records.
- Statement and branch coverage evidence.

The 45 test methods listed here belong to my individual Sprint 3 testing packages. They are reported separately from the team's shared application test suite.

Coverage was measured specifically for the three individual implementation modules under `sprint3/chethan/implementation/`.

## 9. Conclusion

The Sprint 3 individual implementation provides functionality for project member removal, bug status filtering and project membership access checks.

The three requirements are implemented in separate Python modules and verified through an individual testing package containing 45 test methods across specification-based black-box, random-based black-box and white-box testing.

The latest combined execution completed with 45 passed tests, zero failures and zero errors.

Manual symbolic execution analysis and concrete-input concolic-style exploration evidence were also prepared for all three requirements. These activities are accurately described as manual analysis and concolic-style concrete-input exploration rather than automated solver-based execution.

Coverage.py reported:

- 100% statement coverage across the three individual implementation modules.
- 100% branch coverage across the three individual implementation modules.
- 33 of 33 statements covered.
- 16 of 16 branch outcomes covered.
- Zero missed statements and zero partial branches.

These results provide recorded individual implementation and testing evidence for my Sprint 3 contribution to UR13, UR32 and UR37.
