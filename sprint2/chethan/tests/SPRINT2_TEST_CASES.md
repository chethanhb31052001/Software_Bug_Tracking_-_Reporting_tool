
# Sprint 2 — Test Cases

**Contributor:** Chethan  
**Sprint:** Sprint 2  
**Verification date:** 4 December 2026

## UR06 — Protect Account Passwords

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR06-TC01 | Store a user's password | Password is stored as a hash, not plain text | `test_password_is_stored_as_hash_not_plain_text` |
| UR06-TC02 | Verify the correct password | Password verification succeeds | `verify_password()` |
| UR06-TC03 | Verify an incorrect password | Password verification fails | `verify_password()` |

## UR09 — List My Projects

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR09-TC01 | Authenticated user retrieves their projects | User's project list is returned | `test_member_can_view_project_and_project_list` |
| UR09-TC02 | Two users retrieve their project lists | Each user sees their own project | `test_member_can_view_project_and_project_list` |
| UR09-TC03 | User attempts to view another user's project | Other user's project is excluded | `test_member_can_view_project_and_project_list` |

**Improvement:** The project-list test was strengthened to check project visibility isolation between two users. The strengthened test passed individually.

## UR10 — Update a Project

| Test ID | Test scenario | Expected result | Test method |
|---|---|---|---|
| UR10-TC01 | Project creator updates project name and description | HTTP 200; updated information is returned and persisted | `test_creator_can_update_project_name_and_description` |
| UR10-TC02 | Update using a duplicate project name | HTTP 409; duplicate name is rejected | `test_project_update_rejects_duplicate_name` |
| UR10-TC03 | Submit malformed JSON | HTTP 400; request is rejected | `test_project_update_validation_cases` |
| UR10-TC04 | Submit a blank project name | HTTP 400; request is rejected | `test_project_update_validation_cases` |
| UR10-TC05 | Submit a description with an invalid data type | HTTP 400; request is rejected | `test_project_update_validation_cases` |
| UR10-TC06 | Submit an empty update request | HTTP 400; request is rejected | `test_project_update_validation_cases` |

**Additional coverage note:** A dedicated test verifying that a non-creator cannot update another user's project was not identified in the inspected test methods.

## Test Evidence Notes

- Test names refer to the shared project test suite.
- Individual tests for UR06, UR09 and UR10 were previously executed and passed.
- The UR09 test was strengthened to check project visibility isolation between two users.
- UR10 positive update, duplicate-name rejection and invalid-input scenarios are covered by the identified tests.
- The full shared project test suite completed with 50 passed, 0 failed and 0 errors on 4 December 2026.

## Attribution Note

This document maps test scenarios to the shared project test suite. It records verified test coverage and improvements without independently claiming individual authorship of all shared tests.
