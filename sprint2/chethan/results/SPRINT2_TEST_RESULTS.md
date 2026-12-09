# Sprint 2 – Test Execution Results

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. Introduction

This document records the test execution results for the three assigned Sprint 2 user stories:

- UR06 – Protect Account Passwords
- UR09 – List My Projects
- UR10 – Update a Project

Testing evidence is recorded separately for the individual Python modules and the shared Flask application.

## 2. Individual Unit Test Execution

**Test file:** `sprint2/chethan/tests/test_sprint2.py`

**Test framework:** Python `unittest`

**Execution date:** 9 December 2026

**Command executed:**

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

### 2.1 Individual Test Results

| User story | Tests executed | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| UR06 – Password Security | 3 | 3 | 0 | 0 |
| UR09 – List My Projects | 3 | 3 | 0 | 0 |
| UR10 – Update a Project | 7 | 7 | 0 | 0 |
| **Total** | **13** | **13** | **0** | **0** |

- Total tests executed: 13
- Passed: 13
- Failed: 0
- Errors: 0
- Execution time: 0.337 seconds
- Overall result: PASS

### 2.2 Individual Test Coverage

**UR06 – Password Security**

- Password hashing and correct password verification.
- Rejection of an incorrect password.
- Generation of a unique salt for each password hash.

**UR09 – List My Projects**

- Retrieval of projects associated with a user.
- Isolation of project lists between two users.
- Empty result when a user has no associated projects.

**UR10 – Update a Project**

- Successful update by the project creator.
- Rejection of updates by a non-creator.
- Rejection of duplicate project names.
- Validation of blank project names.
- Validation of invalid description data types.
- Rejection of empty update requests.
- Rejection of updates for nonexistent projects.

### 2.3 Execution Evidence

The complete individual test execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 3. Shared Flask Application Test Execution

**Test framework:** Python `unittest`

**Execution date:** 4 December 2026

**Command executed:**

```powershell
python -m unittest test_main -v
```

### 3.1 Shared Application Test Results

| Result | Count |
|---|---:|
| Total tests executed | 50 |
| Passed | 50 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 8.062 seconds |

**Overall result:** PASS.

### 3.2 Relevant Shared Application Evidence

**UR06 – Password Security**

- `test_user_can_log_in_with_correct_password` – Passed.
- `test_login_rejects_wrong_password` – Passed.
- `test_password_is_stored_as_hash_not_plain_text` – Passed.

**UR09 – List My Projects**

- `test_member_can_view_project_and_project_list` – Passed.
- The test verifies that two users see their own associated projects and not each other's projects.
- The project-list test was strengthened to verify membership isolation between users.

**UR10 – Update a Project**

- `test_creator_can_update_project_name_and_description` – Passed.
- `test_project_update_rejects_duplicate_name` – Passed.
- `test_project_update_validation_cases` – Passed.

The shared Flask application test suite verifies the relevant application-level behaviour, including authentication, project retrieval and project updates.

## 4. Overall Test Summary

| Test execution | Total tests | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| Individual Python modules | 13 | 13 | 0 | 0 |
| Shared Flask application | 50 | 50 | 0 | 0 |
| **Combined executions** | **63** | **63** | **0** | **0** |

The two executions are separate test runs and are reported independently.

## 5. Conclusion

All 13 individual unit tests for UR06, UR09 and UR10 passed successfully on 9 December 2026.

The shared Flask application test suite also completed successfully on 4 December 2026, with 50 passed tests, 0 failures and 0 errors.

The results demonstrate successful verification of the individual Python modules and the relevant shared application functionality for the assigned Sprint 2 requirements.
