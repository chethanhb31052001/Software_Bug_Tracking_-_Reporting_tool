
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
| UR04-TC01 | View profile using a valid authentication token | Profile details returned successfully; status 200 | `test_authenticated_user_can_view_own_profile` |
| UR04-TC02 | Attempt to view profile without an authentication token | Request rejected; status 401 | `test_unauthenticated_user_cannot_view_profile` |
| UR04-TC03 | Attempt to view profile using an invalid authentication token | Request rejected; status 401 | `test_invalid_token_cannot_view_profile` |
| UR04-TC04 | Attempt to view profile using an expired authentication token | Request rejected; status 401 | `test_expired_token_cannot_view_profile` |

## 3. UR05 - Update My Profile Name

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR05-TC01 | Update profile name using valid authentication and a valid name | Profile name updated successfully; status 200; updated name persists | `test_authenticated_user_can_update_profile_name` |
| UR05-TC02 | Update profile name with surrounding whitespace | Whitespace is removed and the trimmed name is saved; status 200 | `test_profile_name_is_trimmed` |
| UR05-TC03 | Submit a blank or whitespace-only profile name | Update rejected; status 400 | `test_blank_profile_name_is_rejected` |
| UR05-TC04 | Submit a non-text profile name | Update rejected; status 400 | `test_non_text_profile_name_is_rejected` |
| UR05-TC05 | Submit profile data that is not a dictionary | Update rejected; status 400 | `test_non_json_profile_data_is_rejected` |

## 4. Test Execution Summary

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR01 - Register an Account | 6 | 6 | 0 |
| UR04 - View My Profile | 4 | 4 | 0 |
| UR05 - Update My Profile Name | 5 | 5 | 0 |
| **Total** | **15** | **15** | **0** |

**Overall result: PASS**

All 15 individual Sprint 1 test cases passed during execution of `sprint1.chethan.tests.test_sprint1`.
