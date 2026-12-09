# Sprint 2 – Individual Contributions

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Evidence verification date:** 9 December 2026

## 1. Assigned User Stories

My assigned Sprint 2 requirements were:

- UR23 – Prevent Duplicate Open Bug Reports.
- UR24 – Change a Bug's Status.
- UR25 – Record Status History.
- UR26 – Assign a Bug to a Project Member.

## 2. Individual Implementation Contributions

Prepared individual Python implementation modules for the four assigned user stories.

### UR23 – Prevent Duplicate Open Bug Reports

**File:** `sprint2/kalyan/implementation/duplicate_detection.py`

- Implemented case-insensitive duplicate detection for open bugs.
- Excluded resolved and closed bugs from the check.
- Returned 409 with the existing bug ID.

### UR24 – Change a Bug's Status

**File:** `sprint2/kalyan/implementation/bug_workflow.py`

- Implemented bug status changes for the four supported statuses.
- Added membership and not-found checks.

### UR25 – Record Status History

**File:** `sprint2/kalyan/implementation/bug_workflow.py`

- Recorded old status, new status and user for each genuine change.
- Skipped history entries when the status is unchanged.
- Implemented `get_status_history()` to read the history in order.

### UR26 – Assign a Bug to a Project Member

**File:** `sprint2/kalyan/implementation/bug_assignment.py`

- Implemented bug assignment to project members.
- Rejected non-member assignees and invalid ID types.
- Added requester membership and not-found checks.

## 3. Individual Testing Contributions

**Test file:** `sprint2/kalyan/tests/test_sprint2.py`

Created individual unit tests using Python's `unittest` framework.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR23 – Prevent Duplicate Open Bug Reports | 8 | 8 | 0 |
| UR24 – Change a Bug's Status | 5 | 5 | 0 |
| UR25 – Record Status History | 3 | 3 | 0 |
| UR26 – Assign a Bug to a Project Member | 7 | 7 | 0 |
| **Total** | **23** | **23** | **0** |

**Execution command:**

`python -m unittest sprint2.kalyan.tests.test_sprint2 -v`

**Execution result on 9 December 2026:**

- Tests run: 23
- Passed: 23
- Failed: 0
- Errors: 0
- Execution time: 0.005 seconds

## 4. Documentation Contributions

I prepared the following individual Sprint 2 evidence:

- `user_stories/SPRINT2_USER_STORIES.md` – Assigned user stories and acceptance criteria.
- `implementation/SPRINT2_IMPLEMENTATION.md` – Consolidated implementation summary.
- `implementation/UR23_PREVENT_DUPLICATE_BUGS.md` – UR23 implementation evidence.
- `implementation/UR24_CHANGE_BUG_STATUS.md` – UR24 implementation evidence.
- `implementation/UR25_RECORD_STATUS_HISTORY.md` – UR25 implementation evidence.
- `implementation/UR26_ASSIGN_BUG.md` – UR26 implementation evidence.
- `tests/SPRINT2_TEST_CASES.md` – Individual test cases and expected outcomes.
- `results/SPRINT2_TEST_RESULTS.md` – Individual Sprint 2 test results.
- `results/SPRINT2_PYTHON_TEST_RUN.txt` – Saved Python test execution output.
- `cocomo/COCOMO_II_ESTIMATION.md` – COCOMO II effort and schedule estimate (issue S2-15).
- `evm/EARNED_VALUE_MANAGEMENT.md` – Earned Value Management for my stories (issue S2-16).
- `coverage/TEST_COVERAGE_EVIDENCE.md` – Consolidated coverage for my Sprint 1 and Sprint 2 modules (issue S2-19).
- `review/IMPLEMENTATION_AND_TESTING_REVIEW.md` – My review of the implementation and testing evidence for my stories (issue S2-20).

## 5. Conclusion

My Sprint 2 contributions cover the individual implementation, testing and documentation of UR23, UR24, UR25 and UR26. All 23 individual tests passed.
