# Sprint 1 – Individual Contributions

**Module:** CO7095 Software Measurement and QA

**Contributor:** Vaishnavi Morsu

**Sprint:** Sprint 1

## 1. Assigned User Stories

My assigned Sprint 1 requirements were:

- UR03 – Sign Out.
- UR07 – Create a Project.
- UR12 – List Project Members.

| User story | Agreed story points |
| --- | ---: |
| UR03 – Sign Out | 2 |
| UR07 – Create a Project | 3 |
| UR12 – List Project Members | 2 |
| **Total** | **7** |

## 2. Individual Implementation Contributions

Prepared individual implementation evidence for the three assigned user stories based on the shared project source code.

### UR03 – Sign Out

**File:** `sprint1/vaishnavi/implementation/UR03_Implementation.md`

**Implementation function:** `logout()`

- Supported secure logout for authenticated users.
- Retrieved the Bearer token from the request header.
- Used SHA-256 hashing to identify the stored access token.
- Revoked the access token by removing it from the database.
- Rejected missing and unknown access tokens.
- Prevented further authenticated access using revoked tokens.

### UR07 – Create a Project

**File:** `sprint1/vaishnavi/implementation/UR07_Implementation.md`

**Implementation function:** `create_project()`

- Supported project creation for authenticated users.
- Validated project names and descriptions.
- Rejected blank project names and invalid input.
- Stored project information in the SQLite database.
- Automatically added the project creator as a member.
- Rejected duplicate project names.
- Returned status code 201 for successful project creation.

### UR12 – List Project Members

**File:** `sprint1/vaishnavi/implementation/UR12_Implementation.md`

**Implementation function:** `list_project_members()`

- Supported retrieval of project membership information.
- Validated the requesting user's access token.
- Checked whether the requested project exists.
- Verified that the requesting user belongs to the project.
- Rejected unauthorised requests from non-members.
- Returned project member IDs, names and email addresses.

## 3. Individual Testing Contributions

**Test file:** `test_main.py`

**Test framework:** Python `unittest`

Identified relevant test methods from the shared project test suite for the three assigned user stories.

| User story | Relevant test cases |
| --- | ---: |
| UR03 – Sign Out | 2 |
| UR07 – Create a Project | 3 |
| UR12 – List Project Members | 1 |
| **Total** | **6** |

### UR03 – Sign Out

- `test_user_can_log_out`
- `test_password_and_logout_error_cases`

### UR07 – Create a Project

- `test_project_creation_requires_login`
- `test_duplicate_project_name_is_rejected`
- `test_project_creation_rejects_invalid_inputs`

### UR12 – List Project Members

- `test_creator_can_add_and_list_project_member`

**Execution command:**

    python -m unittest test_main -k test_user_can_log_out -k test_password_and_logout_error_cases -k test_project_creation_requires_login -k test_duplicate_project_name_is_rejected -k test_project_creation_rejects_invalid_inputs -k test_creator_can_add_and_list_project_member -v

The six relevant test methods support verification of the assigned Sprint 1 requirements. Individual execution results require confirmation.

## 4. Documentation Contributions

The following documents provide individual Sprint 1 evidence:

- `user_stories/SPRINT1_USER_STORIES.md` – Assigned user stories and acceptance criteria.
- `implementation/UR03_Implementation.md` – Sign-out implementation evidence.
- `implementation/UR07_Implementation.md` – Project creation implementation evidence.
- `implementation/UR12_Implementation.md` – Project membership implementation evidence.
- `tests/SPRINT1_TEST_CASES.md` – Individual test cases and expected outcomes.
- `results/SPRINT1_TEST_RESULTS.md` – Sprint 1 test execution results.
- `contributions/SPRINT1_INDIVIDUAL_CONTRIBUTIONS.md` – Individual contribution summary.

## 5. Team Collaboration and Reflection

My assigned user stories contributed to the authentication and project management functionality of the software bug tracking and reporting tool.

The sign-out functionality supports secure account access, while project creation and membership retrieval provide the foundation for organising bug reports and managing project users.

These requirements integrate with the functionality assigned to other team members.

Through this work, I developed my understanding of Python, Flask, SQLite, REST APIs, authentication, input validation and software testing.

## 6. Conclusion

My Sprint 1 contributions cover the implementation evidence, testing and documentation of UR03, UR07 and UR12.

The three assigned user stories represent a total of seven agreed story points.

Six relevant integrated test methods have been identified to support verification of the assigned requirements.

