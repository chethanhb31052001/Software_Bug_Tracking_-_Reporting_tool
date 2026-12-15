# Sprint 3 â€“ Individual Contribution Record

- **Student:** Chethan
- **Project:** Software Bug Tracking and Reporting Tool
- **Sprint:** Sprint 3
- **Sprint Period:** 15 December 2026 â€“ 3 January 2027
- **Assigned User Stories:** UR13, UR32 and UR37

## 1. Introduction

This document records my individual contribution to Sprint 3 of the Software Bug Tracking and Reporting Tool.

My assigned responsibility covered the implementation, individual testing and supporting documentation for three user requirements:

1. UR13 â€“ Remove Project Member
2. UR32 â€“ Filter Bugs by Status
3. UR37 â€“ Restrict Project Data to Members

I implemented each requirement in a separate Python module and created an individual test suite to verify the expected functionality.

## 2. Assigned User Stories

| User requirement | Description | Story points |
|---|---|---:|
| UR13 | Remove Project Member | 4 |
| UR32 | Filter Bugs by Status | 2 |
| UR37 | Restrict Project Data to Members | 4 |
| **Total** | **3 user stories** | **10** |

## 3. Individual Implementation Contribution

### UR13 â€“ Remove Project Member

**Implementation:** `sprint3/chethan/implementation/project_member_management.py`

I implemented the `remove_project_member()` function to support controlled removal of project members.

My implementation includes:

- Project existence validation.
- Project creator permission verification.
- Prevention of creator self-removal.
- Validation that the target user is a project member.
- Detection of open bugs assigned to the target member.
- Prevention of removal while open assigned bugs remain.
- Membership deletion and transaction commit when removal is permitted.
- Structured responses with appropriate status codes.

**Individual tests:** 7 passed.

### UR32 â€“ Filter Bugs by Status

**Implementation:** `sprint3/chethan/implementation/bug_status_filter.py`

I implemented the `filter_bugs_by_status()` function to retrieve bugs matching a selected status within a specified project.

My implementation includes:

- Validation against the permitted bug statuses.
- Rejection of invalid status values.
- Parameterised SQL filtering by project ID and bug status.
- Ordering of returned records by bug ID.
- Conversion of database rows into dictionaries.
- Handling of valid filters that return no matching bugs.

**Individual tests:** 5 passed.

### UR37 â€“ Restrict Project Data to Members

**Implementation:** `sprint3/chethan/implementation/project_access_control.py`

I implemented two functions for project membership verification:

- `is_project_member()`
- `check_project_membership()`

My implementation includes:

- Checking membership using the project ID and user ID.
- Returning a Boolean membership result.
- Checking whether the requested project exists.
- Rejecting access when the user is not a member.
- Granting access when membership is confirmed.
- Returning structured responses with appropriate status codes.

**Individual tests:** 7 passed.

## 4. Individual Testing Contribution

I created and maintained the individual Sprint 3 test module:

`sprint3/chethan/tests/test_sprint3.py`

The module contains 19 unit tests across three test classes.

| Requirement | Test class | Tests |
|---|---|---:|
| UR13 | `TestProjectMemberManagement` | 7 |
| UR32 | `TestBugStatusFilter` | 5 |
| UR37 | `TestProjectAccessControl` | 7 |
| **Total** | | **19** |

**Test command:**

```powershell
python -m unittest sprint3.chethan.tests.test_sprint3 -v
```

**Verified execution result:**

- Tests run: 19
- Passed: 19
- Failures: 0
- Errors: 0
- Execution time: 0.007 seconds
- Overall result: `OK`

The execution output is retained in:

`sprint3/chethan/results/SPRINT3_PYTHON_TEST_RUN.txt`

The documented test results are retained in:

`sprint3/chethan/results/SPRINT3_TEST_RESULTS.md`

These 19 tests are my individual Sprint 3 tests and are reported separately from the team's shared application test suite.

## 5. Documentation Contribution

I prepared the following supporting documentation for my assigned work.

### Implementation documentation

- `implementation/UR13_REMOVE_PROJECT_MEMBER.md`
- `implementation/UR32_FILTER_BUGS_BY_STATUS.md`
- `implementation/UR37_RESTRICT_PROJECT_DATA_TO_MEMBERS.md`
- `implementation/SPRINT3_IMPLEMENTATION.md`

### Testing documentation

- `tests/SPRINT3_TEST_CASES.md`
- `results/SPRINT3_TEST_RESULTS.md`
- `results/SPRINT3_PYTHON_TEST_RUN.txt`

### Contribution documentation

- `contributions/SPRINT3_CONTRIBUTIONS.md`

These documents record the requirements, implementation logic, test cases, execution results and my individual responsibilities.

## 6. Individual Contribution Summary

| Contribution area | Work completed |
|---|---|
| Requirement implementation | 3 Python modules |
| Individual user stories | UR13, UR32 and UR37 |
| Individual story points | 10 |
| Individual unit tests | 19 |
| Test execution evidence | Saved |
| Requirement documentation | 3 documents |
| Implementation report | Prepared |
| Test-case documentation | Prepared |
| Test-results documentation | Prepared |

## 7. Scope and Integration Status

This contribution record covers my individual Sprint 3 implementation and its unit-level verification.

The membership helper functions implemented for UR37 have been tested independently. Integration of these helper functions into the shared Flask application's routes is a separate activity and is not claimed as completed by the individual unit test results recorded here.

The team's shared application files and shared test suite are kept distinct from my individual Sprint 3 implementation evidence.

## 8. Conclusion

I completed the individual implementation, unit testing and supporting documentation for my three assigned Sprint 3 user requirements: UR13, UR32 and UR37.

The individual test suite contains 19 tests, all of which passed in the recorded execution. The implementation modules, requirement documents, test cases and execution evidence provide a traceable record of my Sprint 3 contribution.
