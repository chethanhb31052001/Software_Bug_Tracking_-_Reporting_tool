# Sprint 1 - Individual Test Cases

**Contributor:** Chethan  
**Module:** CO7095 Software Measurement and QA  
**Project:** Software Bug Tracking and Reporting Tool  
**Sprint:** Sprint 1  
**Assigned user stories:** UR01, UR04, UR05

## 1. UR01 - Register an Account

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR01-TC01 | Register a new user with valid details | Account created; status 201 | `test_valid_registration_creates_account` |
| UR01-TC02 | Register with invalid details, such as an empty name | Registration rejected; status 400 | `test_registration_rejects_invalid_details` |
| UR01-TC03 | Submit non-text registration fields | Registration rejected; status 400 | `test_registration_rejects_non_text_fields` |
| UR01-TC04 | Register using an existing email address | Registration rejected; status 409 | `test_duplicate_email_is_rejected` |
| UR01-TC05 | Register using an email containing uppercase letters and surrounding spaces | Account created with normalised email; status 201 | `test_email_is_normalised` |
| UR01-TC06 | Verify password storage and password verification | Password is stored as a hash; correct password verifies and incorrect password fails | `test_password_is_stored_as_hash` |

## 2. UR04 - View My Profile

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR04-TC01 | Authenticated user requests their own profile | Own profile details returned; status 200 | `test_authenticated_user_can_view_own_profile` |
| UR04-TC02 | User requests their profile without authentication | Request rejected; status 401 | `test_unauthenticated_user_cannot_view_profile` |
| UR04-TC03 | User submits an invalid authentication token | Request rejected; status 401 | `test_invalid_token_cannot_view_profile` |
| UR04-TC04 | User submits an expired authentication token | Request rejected; status 401 | `test_expired_token_cannot_view_profile` |

## 3. UR05 - Update My Profile Name

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR05-TC01 | Authenticated user updates their name with valid text | Name updated successfully; status 200 | `test_authenticated_user_can_update_profile_name` |
| UR05-TC02 | User submits a name with leading and trailing spaces | Name is trimmed and updated; status 200 | `test_profile_name_is_trimmed` |
| UR05-TC03 | User submits a blank or whitespace-only name | Update rejected; status 400 | `test_blank_profile_name_is_rejected` |
| UR05-TC04 | User submits a non-text profile name | Update rejected; status 400 | `test_non_text_profile_name_is_rejected` |
| UR05-TC05 | User submits data that is not a dictionary | Update rejected; status 400 | `test_non_json_profile_data_is_rejected` |

## 4. Test Execution and Evidence

The test cases above correspond to the individual Python test methods in:

`tests/test_sprint1.py`

The individual test suite is executed using:

`python -m unittest sprint1.chethan.tests.test_sprint1 -v`

Recorded execution result on 9 December 2026:

- Total test cases: 15
- Passed: 15
- Failed: 0
- Errors: 0

The saved execution output is maintained in:

`results/SPRINT1_PYTHON_TEST_RUN.txt`

The detailed test results are maintained in:

`results/SPRINT1_TEST_RESULTS.md`

## 5. Scope

This document covers the individual test cases for the three assigned Sprint 1 user stories: UR01, UR04 and UR05.

All 15 test cases are mapped to their corresponding methods in the individual Sprint 1 test suite.