
# Sprint 2 – Individual Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Test execution date:** 9 December 2026
**Test framework:** Python `unittest`

## 1. Introduction

This document describes the individual unit test cases prepared for the three assigned Sprint 2 user stories:

- UR06 – Protect Account Passwords
- UR09 – List My Projects
- UR10 – Update a Project

The tests are implemented in `sprint2/chethan/tests/test_sprint2.py` and use Python's `unittest` framework.

## 2. UR06 – Protect Account Passwords

**Implementation module:** `sprint2/chethan/implementation/password_security.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR06-TC01 | `test_password_is_stored_as_hash_not_plain_text` | Verify that a password is stored as a salted hash rather than plain text and that the correct password can be verified. | The stored value differs from the original password and verification succeeds. |
| UR06-TC02 | `test_password_verification_rejects_wrong_password` | Verify password validation using an incorrect password. | Verification returns `False`. |
| UR06-TC03 | `test_each_password_receives_a_unique_salt` | Verify that separate password hashing operations generate different salts. | The generated stored hash values are different. |

## 3. UR09 – List My Projects

**Implementation module:** `sprint2/chethan/implementation/project_access.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR09-TC01 | `test_user_receives_only_their_associated_projects` | Verify that a user receives projects linked to their membership. | Only projects associated with the specified user are returned. |
| UR09-TC02 | `test_projects_are_isolated_between_users` | Verify that two users cannot see each other's projects through the project retrieval function. | Each user receives only their own associated projects. |
| UR09-TC03 | `test_user_with_no_projects_receives_empty_list` | Verify the result when a user has no project memberships. | An empty list is returned. |

## 4. UR10 – Update a Project

**Implementation module:** `sprint2/chethan/implementation/project_management.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR10-TC01 | `test_creator_can_update_project_name_and_description` | Verify that the project creator can update the project name and description. | The update succeeds and the new values are stored. |
| UR10-TC02 | `test_non_creator_cannot_update_project` | Verify that a user who did not create the project cannot update it. | The operation returns status code `403`. |
| UR10-TC03 | `test_duplicate_project_name_is_rejected` | Verify that an update using an existing project name is rejected. | The operation returns status code `409`. |
| UR10-TC04 | `test_blank_project_name_is_rejected` | Verify that a blank project name is not accepted. | The operation returns status code `400`. |
| UR10-TC05 | `test_invalid_description_type_is_rejected` | Verify that a description with an invalid data type is rejected. | The operation returns status code `400`. |
| UR10-TC06 | `test_empty_update_is_rejected` | Verify that an update request without any fields is rejected. | The operation returns status code `400`. |
| UR10-TC07 | `test_nonexistent_project_is_rejected` | Verify that an update for a project that does not exist is rejected. | The operation returns status code `404`. |

## 5. Test Execution Summary

The individual test module was executed using:

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR06 – Password Security | 3 | 3 | 0 |
| UR09 – List My Projects | 3 | 3 | 0 |
| UR10 – Update a Project | 7 | 7 | 0 |
| **Total** | **13** | **13** | **0** |

**Execution date:** 9 December 2026
**Overall result:** PASS

## 6. Test Evidence

The individual test implementation is available in:

`sprint2/chethan/tests/test_sprint2.py`

The recorded execution output is available in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`
