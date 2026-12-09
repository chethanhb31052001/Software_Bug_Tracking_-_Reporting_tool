# Sprint 1 - Individual Contribution Evidence

**Contributor:** Chethan  
**Module:** CO7095 Software Measurement and QA  
**Sprint:** Sprint 1  
**Period:** 2-23 November 2026  
**Evidence verification date:** 9 December 2026

## 1. Assigned User Stories

My assigned Sprint 1 requirements were:

- UR01 - Register an account
- UR04 - View my profile
- UR05 - Update my profile name

## 2. Individual Implementation Contributions

I prepared individual Python implementations for my assigned user stories.

| User Story | Implementation file | Main functionality |
|---|---|---|
| UR01 - Account Registration | `../implementation/registration.py` | Account registration, input validation, email normalisation, password hashing and duplicate email handling |
| UR04 - View My Profile | `../implementation/profile_management.py` | Bearer token authentication, session validation and retrieval of the authenticated user's profile |
| UR05 - Update My Profile Name | `../implementation/profile_management.py` | Profile name validation and updating the authenticated user's name |

The implementations use SQLite for database operations.

## 3. Individual Testing Contributions

I created the individual test suite:

`../tests/test_sprint1.py`

The test suite covers all three assigned user stories.

| User Story | Individual tests passed |
|---|---:|
| UR01 - Account Registration | 6 |
| UR04 - View My Profile | 4 |
| UR05 - Update My Profile Name | 5 |
| **Total** | **15** |

The individual test suite was executed using:

`python -m unittest sprint1.chethan.tests.test_sprint1 -v`

**Execution result on 9 December 2026:**

- Tests run: 15
- Passed: 15
- Failed: 0
- Errors: 0
- Execution time: 0.941 seconds

The execution output is saved in:

`../results/SPRINT1_PYTHON_TEST_RUN.txt`

## 4. Documentation Contributions

I prepared the following individual Sprint 1 evidence:

- `contributions/SPRINT1_CONTRIBUTIONS.md` - Individual contribution summary.
- `../user_stories/SPRINT1_USER_STORIES.md` - Assigned user stories and acceptance criteria.
- `../implementation/SPRINT1_IMPLEMENTATION.md` - Consolidated implementation summary.
- `../implementation/UR01_REGISTRATION.md` - UR01 implementation evidence.
- `../implementation/UR04_VIEW_PROFILE.md` - UR04 implementation evidence.
- `../implementation/UR05_UPDATE_PROFILE.md` - UR05 implementation evidence.
- `../tests/SPRINT1_TEST_CASES.md` - Individual test cases and expected outcomes.
- `../results/SPRINT1_TEST_RESULTS.md` - Individual Sprint 1 test results.
- `../results/SPRINT1_PYTHON_TEST_RUN.txt` - Saved Python test execution output.

## 5. Shared Project Test Verification

The shared project test suite was also executed using:

`python -m unittest test_main -v`

The recorded result from 4 December 2026 was:

- Tests run: 50
- Passed: 50
- Failed: 0
- Errors: 0

This is the shared project test suite result. The individual Sprint 1 test result is recorded separately in Section 3.

## 6. Conclusion

My Sprint 1 contributions cover the individual implementation, testing and documentation of UR01, UR04 and UR05.

The individual implementation files, test cases, test results and saved execution output provide evidence of the work completed for my three assigned user stories.


