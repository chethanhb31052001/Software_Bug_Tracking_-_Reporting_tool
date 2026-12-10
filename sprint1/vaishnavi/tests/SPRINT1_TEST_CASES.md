# Sprint 1 - Individual Test Cases

**Contributor:** Vaishnavi Morsu

**Module:** CO7095 Software Measurement and QA

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 1

**Assigned user stories:** UR03, UR07, UR12

## 1. UR03 - Sign Out

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR03-TC01 | Sign out using a valid access token | Logout successful; status 200 | `test_user_can_log_out` |
| UR03-TC02 | Access a protected resource using a revoked token | Access rejected; status 401 | `test_user_can_log_out` |
| UR03-TC03 | Sign out without an access token | Request rejected; status 401 | `test_password_and_logout_error_cases` |
| UR03-TC04 | Sign out using an unknown token | Request rejected; status 401 | `test_password_and_logout_error_cases` |

## 2. UR07 - Create a Project

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR07-TC01 | Create a project without authentication | Request rejected; status 401 | `test_project_creation_requires_login` |
| UR07-TC02 | Create a project with a duplicate name | Request rejected; status 409 | `test_duplicate_project_name_is_rejected` |
| UR07-TC03 | Create a project using invalid JSON input | Request rejected; status 400 | `test_project_creation_rejects_invalid_inputs` |
| UR07-TC04 | Create a project with an empty name | Request rejected; status 400 | `test_project_creation_rejects_invalid_inputs` |
| UR07-TC05 | Create a project with an invalid name data type | Request rejected; status 400 | `test_project_creation_rejects_invalid_inputs` |

## 3. UR12 - List Project Members

| Test ID | Test scenario | Expected result | Related test method |
|---|---|---|---|
| UR12-TC01 | Retrieve project members as an authorised member | Member list returned; status 200 | `test_creator_can_add_and_list_project_member` |
| UR12-TC02 | Retrieve membership information after adding a new member | Updated membership list contains both members | `test_creator_can_add_and_list_project_member` |

## 4. Test Coverage Summary

| User Story | Test Scenarios | Automated Test Methods |
|---|---:|---:|
| UR03 - Sign Out | 4 | 2 |
| UR07 - Create a Project | 5 | 3 |
| UR12 - List Project Members | 2 | 1 |
| **Total** | **11** | **6** |

## 5. Testing Environment

- Programming language: Python
- Web framework: Flask
- Database: SQLite
- Testing framework: unittest
- Development environment: Visual Studio Code
- Version control: GitHub
- Source test file: test_main.py

## 6. Test Execution Command

```bash
python -m unittest test_main -k test_user_can_log_out -k test_password_and_logout_error_cases -k test_project_creation_requires_login -k test_duplicate_project_name_is_rejected -k test_project_creation_rejects_invalid_inputs -k test_creator_can_add_and_list_project_member -v
```

## 7. Implementation Evidence

### UR03 - Sign Out

- [Python Implementation](../implementation/UR03_Implementation.py)
- [Implementation Documentation](../implementation/UR03_Implementation.md)

### UR07 - Create a Project

- [Python Implementation](../implementation/UR07_Implementation.py)
- [Implementation Documentation](../implementation/UR07_Implementation.md)

### UR12 - List Project Members

- [Python Implementation](../implementation/UR12_Implementation.py)
- [Implementation Documentation](../implementation/UR12_Implementation.md)


## 9. Conclusion

The individual Sprint 1 test cases cover authentication, access token revocation, project creation, input validation and project membership retrieval.

A total of 11 test scenarios are associated with six existing automated test methods from the shared project test suite.

Additional dedicated tests are recommended for repeated logout, automatic creator membership and unauthorised membership retrieval.

Individual execution results require confirmation.

