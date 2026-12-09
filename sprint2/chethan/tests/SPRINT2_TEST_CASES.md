# Sprint 2 – Individual Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Individual test verification date:** 9 December 2026
**Shared application test verification date:** 4 December 2026

## 1. Introduction

This document records the test cases for the three user stories assigned during Sprint 2:

- UR06 – Protect Account Passwords
- UR09 – List My Projects
- UR10 – Update a Project

The test evidence is divided into two categories:

1. Individual unit tests for the Python modules under `sprint2/chethan/implementation/`.
2. Relevant tests from the shared Flask application test suite.

The individual unit tests use Python's built-in `unittest` framework. The project-access and project-management tests use in-memory SQLite databases.

## 2. UR06 – Protect Account Passwords

### 2.1 Individual Unit Test Cases

**Implementation module:** `password_security.py`

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR06-TC01 | Store a user's password | Password is stored as a hash, not plaintext, and the correct password verifies successfully | `test_password_is_stored_as_hash_not_plain_text` |
| UR06-TC02 | Verify an incorrect password | Password verification returns `False` | `test_password_verification_rejects_wrong_password` |
| UR06-TC03 | Hash the same password more than once | Each hashing operation produces a different stored value because a new salt is generated | `test_each_password_receives_a_unique_salt` |

### 2.2 Shared Application Test Cases

The following tests were identified in the shared application test suite:

| Test scenario | Expected result | Test method |
|---|---|---|
| Log in using the correct password | Authentication succeeds | `test_user_can_log_in_with_correct_password` |
| Log in using an incorrect password | Authentication is rejected | `test_login_rejects_wrong_password` |
| Store a user's password | Password is stored as a hash rather than plaintext | `test_password_is_stored_as_hash_not_plain_text` |

## 3. UR09 – List My Projects

### 3.1 Individual Unit Test Cases

**Implementation module:** `project_access.py`

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR09-TC01 | Retrieve projects associated with a user | Only the user's associated projects are returned | `test_user_receives_only_their_associated_projects` |
| UR09-TC02 | Two users retrieve their project lists | Each user receives only their own associated projects | `test_projects_are_isolated_between_users` |
| UR09-TC03 | Retrieve projects for a user without memberships | An empty list is returned | `test_user_with_no_projects_receives_empty_list` |

### 3.2 Shared Application Test Cases

The shared Flask application test:

`test_member_can_view_project_and_project_list`

verifies project retrieval and membership isolation.

The test was strengthened to:

- Create two users.
- Create projects associated with the respective users.
- Verify that each user can retrieve their own project.
- Verify that each user cannot retrieve the other user's project.

**Expected result:** Each authenticated user receives only the projects associated with their membership records.

**Result:** The strengthened test passed individually.

## 4. UR10 – Update a Project

### 4.1 Individual Unit Test Cases

**Implementation module:** `project_management.py`

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR10-TC01 | Project creator updates project name and description | Update succeeds with status 200 and the database contains the updated information | `test_creator_can_update_project_name_and_description` |
| UR10-TC02 | Non-creator attempts to update a project | Update is rejected with status 403 | `test_non_creator_cannot_update_project` |
| UR10-TC03 | Update using a duplicate project name | Update is rejected with status 409 | `test_duplicate_project_name_is_rejected` |
| UR10-TC04 | Submit a blank project name | Update is rejected with status 400 | `test_blank_project_name_is_rejected` |
| UR10-TC05 | Submit a description with an invalid data type | Update is rejected with status 400 | `test_invalid_description_type_is_rejected` |
| UR10-TC06 | Submit an empty update request | Update is rejected with status 400 | `test_empty_update_is_rejected` |
| UR10-TC07 | Update a nonexistent project | Update is rejected with status 404 | `test_nonexistent_project_is_rejected` |

### 4.2 Shared Application Test Cases

The following tests were identified in the shared application test suite:

| Test scenario | Expected result | Test method |
|---|---|---|
| Creator updates project name and description | HTTP 200; updated information is returned and persisted | `test_creator_can_update_project_name_and_description` |
| Update using a duplicate project name | HTTP 409; duplicate name is rejected | `test_project_update_rejects_duplicate_name` |
| Submit malformed JSON or invalid update data | HTTP 400; invalid request is rejected | `test_project_update_validation_cases` |

The shared Flask route also contains a creator-permission check. A dedicated non-creator update test was not identified among the inspected shared test methods. The individual unit test suite includes a dedicated test for this permission check.

## 5. Individual Test Execution

**Test file:** `sprint2/chethan/tests/test_sprint2.py`

**Execution command:**

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

### 5.1 Test Summary

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR06 – Password Security | 3 | 3 | 0 |
| UR09 – List My Projects | 3 | 3 | 0 |
| UR10 – Update a Project | 7 | 7 | 0 |
| **Total** | **13** | **13** | **0** |

### 5.2 Execution Result

- Total tests executed: 13
- Passed: 13
- Failed: 0
- Errors: 0
- Execution time: 0.337 seconds
- Overall result: PASS

The complete execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 6. Shared Application Test Suite

The shared Flask application test suite was executed on 4 December 2026.

**Execution command:**

```powershell
python -m unittest test_main -v
```

### 6.1 Execution Result

| Result | Count |
|---|---:|
| Total tests | 50 |
| Passed | 50 |
| Failed | 0 |
| Errors | 0 |
| Execution time | 8.062 seconds |

**Overall result:** PASS.

The shared application test results are documented separately in `SPRINT2_TEST_RESULTS.md`.

## 7. Conclusion

The test cases cover password security, project membership isolation and project-update validation and permissions.

The individual test suite contains 13 test cases across the three assigned user stories, and all 13 passed.

The shared Flask application test suite also completed successfully with 50 passed tests, 0 failures and 0 errors.

The individual and shared application test evidence provides verification of the assigned Sprint 2 requirements at both module and application levels.
