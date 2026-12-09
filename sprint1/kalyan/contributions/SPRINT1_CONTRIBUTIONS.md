# Sprint 1 – Individual Contributions

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)
**Evidence verification date:** 9 December 2026

## 1. Assigned User Stories

My assigned Sprint 1 requirements were:

- UR14 – Submit a Bug Report.
- UR18 – Set Bug Severity.
- UR20 – View Project Bugs.
- UR21 – View a Bug Report.
- UR22 – Edit a Bug Report.

## 2. Individual Implementation Contributions

Prepared individual Python implementation modules for the five assigned user stories.

### UR14 – Submit a Bug Report

**File:** `sprint1/kalyan/implementation/bug_reporting.py`

- Implemented bug report submission for project members.
- Validated title, description, severity, priority and the optional text fields.
- Fixed defect DEF-01 (non-text optional fields caused HTTP 500 in the shared route).
- Used parameterised SQL statements.

### UR18 – Set Bug Severity

**File:** `sprint1/kalyan/implementation/bug_reporting.py`

- Implemented `validate_severity()` for the four supported severity values.
- Applied the check when submitting and editing bugs.
- Set `medium` as the default severity.

### UR20 – View Project Bugs

**File:** `sprint1/kalyan/implementation/bug_viewing.py`

- Implemented the project bug list for members.
- Filtered results by project ID and ordered them by bug ID.
- Returned an empty list for projects without bugs.

### UR21 – View a Bug Report

**File:** `sprint1/kalyan/implementation/bug_viewing.py`

- Implemented bug detail retrieval using both bug ID and project ID.
- Returned 404 for missing bugs and bugs from other projects.
- Returned 403 for non-members.

### UR22 – Edit a Bug Report

**File:** `sprint1/kalyan/implementation/bug_editing.py`

- Implemented bug editing for the supported fields.
- Validated text values, blank title/description, severity and priority.
- Added membership and not-found checks.

## 3. Individual Testing Contributions

**Test file:** `sprint1/kalyan/tests/test_sprint1.py`

Created individual unit tests using Python's `unittest` framework.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR14 – Submit a Bug Report | 8 | 8 | 0 |
| UR18 – Set Bug Severity | 5 | 5 | 0 |
| UR20 – View Project Bugs | 4 | 4 | 0 |
| UR21 – View a Bug Report | 4 | 4 | 0 |
| UR22 – Edit a Bug Report | 9 | 9 | 0 |
| **Total** | **30** | **30** | **0** |

**Execution command:**

`python -m unittest sprint1.kalyan.tests.test_sprint1 -v`

**Execution result on 9 December 2026:**

- Tests run: 30
- Passed: 30
- Failed: 0
- Errors: 0
- Execution time: 0.005 seconds

## 4. Documentation Contributions

I prepared the following individual Sprint 1 evidence:

- `user_stories/SPRINT1_USER_STORIES.md` – Assigned user stories and acceptance criteria.
- `implementation/SPRINT1_IMPLEMENTATION.md` – Consolidated implementation summary.
- `implementation/UR14_SUBMIT_BUG_REPORT.md` – UR14 implementation evidence.
- `implementation/UR18_SET_BUG_SEVERITY.md` – UR18 implementation evidence.
- `implementation/UR20_VIEW_PROJECT_BUGS.md` – UR20 implementation evidence.
- `implementation/UR21_VIEW_BUG_REPORT.md` – UR21 implementation evidence.
- `implementation/UR22_EDIT_BUG_REPORT.md` – UR22 implementation evidence.
- `tests/SPRINT1_TEST_CASES.md` – Individual test cases and expected outcomes.
- `results/SPRINT1_TEST_RESULTS.md` – Individual Sprint 1 test results.
- `results/SPRINT1_PYTHON_TEST_RUN.txt` – Saved Python test execution output.

## 5. Conclusion

My Sprint 1 contributions cover the individual implementation, testing and documentation of UR14, UR18, UR20, UR21 and UR22. All 30 individual tests passed.
