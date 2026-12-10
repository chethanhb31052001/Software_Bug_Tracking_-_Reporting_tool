# Sprint 1 – Test Execution Results

**Module:** CO7095 Software Measurement and QA

**Contributor:** Vaishnavi Morsu

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 1

**Testing Framework:** Python unittest

**Source Test File:** test_main.py

## 1. Testing Overview

The purpose of Sprint 1 testing is to verify the functionality, reliability and security of the three assigned user stories:

- UR03 – Sign Out
- UR07 – Create a Project
- UR12 – List Project Members

The test cases cover authentication, access token revocation, input validation, project creation and project membership management.

## 2. UR03 – Sign Out

| Test Case | Expected Result |
|---|---|
| Valid user logout | HTTP 200 |
| Access using a revoked token | HTTP 401 |
| Missing or invalid logout token | HTTP 401 |

**Relevant automated test methods:**

- test_user_can_log_out
- test_password_and_logout_error_cases

**Total automated tests identified:** 2

**Implementation evidence:**

- [Python Implementation](../implementation/UR03_Implementation.py)
- [Implementation Documentation](../implementation/UR03_Implementation.md)

## 3. UR07 – Create a Project

| Test Case | Expected Result |
|---|---|
| Valid project creation | HTTP 201 |
| Duplicate project name | HTTP 409 |
| Unauthenticated project creation | HTTP 401 |
| Invalid project input | HTTP 400 |
| Automatic creator membership | Creator added to project |

**Relevant automated test methods:**

- test_project_creation_requires_login
- test_duplicate_project_name_is_rejected
- test_project_creation_rejects_invalid_inputs

**Total automated tests identified:** 3

**Implementation evidence:**

- [Python Implementation](../implementation/UR07_Implementation.py)
- [Implementation Documentation](../implementation/UR07_Implementation.md)

## 4. UR12 – List Project Members

| Test Case | Expected Result |
|---|---|
| Authorised membership retrieval | HTTP 200 |
| Retrieve project member details | Valid JSON response |
| Unauthorised non-member access | HTTP 403 |
| Project does not exist | HTTP 404 |

**Relevant automated test method:**

- test_creator_can_add_and_list_project_member

**Total automated tests identified:** 1

**Implementation evidence:**

- [Python Implementation](../implementation/UR12_Implementation.py)
- [Implementation Documentation](../implementation/UR12_Implementation.md)

## 5. Individual Test Execution Summary

| User Story | Automated Tests Identified | Execution Status |
|---|---:|---|
| UR03 – Sign Out | 2 | Pending verification |
| UR07 – Create a Project | 3 | Pending verification |
| UR12 – List Project Members | 1 | Pending verification |
| **Total** | **6** | **Pending verification** |

## 6. Shared Project Test Results

The later shared project test suite was reported as follows:

| Metric | Reported Result |
|---|---:|
| Total Tests | 50 |
| Tests Passed | 50 |
| Tests Failed | 0 |
| Errors | 0 |
| Pass Percentage | 100% |
| Execution Time | 8.062 seconds |

These results relate to the shared project test suite and do not represent a separate Sprint 1 individual test execution.

## 7. Test Execution Command

```bash
python -m unittest test_main -k test_user_can_log_out -k test_password_and_logout_error_cases -k test_project_creation_requires_login -k test_duplicate_project_name_is_rejected -k test_project_creation_rejects_invalid_inputs -k test_creator_can_add_and_list_project_member -v
```


## 9. Conclusion

The Sprint 1 implementation evidence covers the three assigned user stories, UR03, UR07 and UR12.

Six relevant automated test methods have been identified to support verification of authentication, project creation and project membership functionality.

The shared project test results indicate successful integrated testing. Individual Sprint 1 execution results require confirmation.

