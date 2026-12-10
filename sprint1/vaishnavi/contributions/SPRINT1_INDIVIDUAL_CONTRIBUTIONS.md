# Sprint 1 – Individual Contributions

**Module:** CO7095 Software Measurement and QA

**Contributor:** Vaishnavi Morsu

**Project:** Software Bug Tracking and Reporting Tool

**Sprint:** Sprint 1

## 1. Assigned User Stories

| User Story | Description | Story Points |
|---|---|---:|
| UR03 | Sign Out | 2 |
| UR07 | Create a Project | 3 |
| UR12 | List Project Members | 2 |
| **Total** | | **7** |

## 2. Individual Implementation Contributions

### UR03 – Sign Out

- Secure user logout functionality.
- Bearer token authentication.
- SHA-256 access token hashing.
- Access token revocation from the SQLite database.
- Rejection of invalid and revoked tokens.
- Prevention of unauthorised access after logout.

**Implementation evidence:**

- [Python Implementation](../implementation/UR03_Implementation.py)
- [Implementation Documentation](../implementation/UR03_Implementation.md)

### UR07 – Create a Project

- Project creation functionality.
- Project name and description validation.
- User authentication before project creation.
- Storage of project information in SQLite.
- Automatic addition of the project creator as a member.
- Prevention of duplicate project names.
- Appropriate success and error responses.

**Implementation evidence:**

- [Python Implementation](../implementation/UR07_Implementation.py)
- [Implementation Documentation](../implementation/UR07_Implementation.md)

### UR12 – List Project Members

- Project membership retrieval functionality.
- Access token validation.
- Project existence verification.
- Project membership authorisation.
- Prevention of unauthorised access by non-members.
- Retrieval of member IDs, names and email addresses.
- JSON response containing project membership information.

**Implementation evidence:**

- [Python Implementation](../implementation/UR12_Implementation.py)
- [Implementation Documentation](../implementation/UR12_Implementation.md)

## 3. Individual Testing Contributions

**Testing framework:** Python unittest

**Source test file:** test_main.py

### UR03 – Sign Out

- test_user_can_log_out
- test_password_and_logout_error_cases

### UR07 – Create a Project

- test_project_creation_requires_login
- test_duplicate_project_name_is_rejected
- test_project_creation_rejects_invalid_inputs

### UR12 – List Project Members

- test_creator_can_add_and_list_project_member

### Testing Summary

| User Story | Test Cases Identified |
|---|---:|
| UR03 – Sign Out | 2 |
| UR07 – Create a Project | 3 |
| UR12 – List Project Members | 1 |
| **Total** | **6** |

The shared project test suite was reported as passing with 50 tests, 0 failures and 0 errors.

Separate execution of the six identified Sprint 1 tests requires confirmation.

**Testing evidence:**

- [Sprint 1 Test Cases](../tests/SPRINT1_TEST_CASES.md)
- [Sprint 1 Test Results](../results/SPRINT1_TEST_RESULTS.md)

## 4. Documentation Contributions

The individual Sprint 1 documentation includes:

- User stories and acceptance criteria.
- Individual Python implementation files.
- Implementation evidence documents.
- Test cases and expected outcomes.
- Test execution results.
- Individual contribution summary.

**User story evidence:**

- [Sprint 1 User Stories](../user_stories/SPRINT1_USER_STORIES.md)

## 5. Team Collaboration

My assigned user stories contributed to the authentication and project management modules of the software bug tracking and reporting tool.

The sign-out functionality supports secure account access. Project creation and membership retrieval provide the foundation for organising bug reports and managing project users.

These functionalities integrate with the requirements assigned to other team members.

## 6. Individual Reflection

Through Sprint 1, I developed my understanding of:

- Python programming.
- Flask REST API development.
- SQLite database management.
- Authentication and authorisation.
- Input validation and error handling.
- Automated software testing.
- GitHub version control and documentation.
- Agile Scrum methodology.

## 7. Conclusion

My Sprint 1 contribution covers three assigned user stories, representing seven agreed story points.

The implementation evidence demonstrates the authentication and project management functionality required by UR03, UR07 and UR12.

Six relevant automated test cases were identified to support verification of the assigned requirements.

