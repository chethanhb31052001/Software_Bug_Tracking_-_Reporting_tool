
# Sprint 2 – Assigned User Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. Introduction

This document records the three user stories assigned for my individual Sprint 2 work:

- UR06 – Protect Account Passwords
- UR09 – List My Projects
- UR10 – Update a Project

Each user story includes its description, acceptance criteria and corresponding implementation and test evidence.

## 2. UR06 – Protect Account Passwords

**User Story ID:** UR06
**Title:** Protect Account Passwords

**User Story:**

As a registered user, I want my password to be stored securely so that my account credentials are protected.

### Acceptance Criteria

1. Passwords must not be stored as plain text.
2. Passwords must be hashed using PBKDF2-HMAC-SHA256.
3. A randomly generated salt must be used for each password.
4. The salt and password hash must be stored together.
5. The system must verify a submitted password against the stored hash.
6. An incorrect password must fail verification.

**Implementation Evidence:**

`sprint2/chethan/implementation/password_security.py`

**Test Evidence:**

- `test_password_is_stored_as_hash_not_plain_text`
- `test_password_verification_rejects_wrong_password`
- `test_each_password_receives_a_unique_salt`

## 3. UR09 – List My Projects

**User Story ID:** UR09
**Title:** List My Projects

**User Story:**

As a registered user, I want to view the projects associated with my account so that I can access the projects I belong to.

### Acceptance Criteria

1. An authenticated user must be able to retrieve their associated projects.
2. The returned project list must contain only projects linked to that user's membership.
3. Projects belonging only to other users must not appear in the returned list.
4. A user with no project memberships must receive an empty list.
5. The returned projects must be ordered by project ID.

**Implementation Evidence:**

`sprint2/chethan/implementation/project_access.py`

**Test Evidence:**

- `test_user_receives_only_their_associated_projects`
- `test_projects_are_isolated_between_users`
- `test_user_with_no_projects_receives_empty_list`

## 4. UR10 – Update a Project

**User Story ID:** UR10
**Title:** Update a Project

**User Story:**

As a project creator, I want to update my project's name or description so that its information remains accurate.

### Acceptance Criteria

1. The project creator must be able to update the project name.
2. The project creator must be able to update the project description.
3. A user who is not the project creator must not be permitted to update the project.
4. The project name must not be blank.
5. The project description must be text.
6. An update request must contain at least one field to update.
7. A duplicate project name must be rejected.
8. An update request for a nonexistent project must be rejected.
9. Successful changes must be saved to the database.

**Implementation Evidence:**

`sprint2/chethan/implementation/project_management.py`

**Test Evidence:**

- `test_creator_can_update_project_name_and_description`
- `test_non_creator_cannot_update_project`
- `test_duplicate_project_name_is_rejected`
- `test_blank_project_name_is_rejected`
- `test_invalid_description_type_is_rejected`
- `test_empty_update_is_rejected`
- `test_nonexistent_project_is_rejected`

## 5. Sprint 2 Test Summary

The three assigned user stories are covered by 13 individual unit tests.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR06 – Protect Account Passwords | 3 | 3 | 0 |
| UR09 – List My Projects | 3 | 3 | 0 |
| UR10 – Update a Project | 7 | 7 | 0 |
| **Total** | **13** | **13** | **0** |

**Test execution date:** 9 December 2026
**Overall result:** PASS

## 6. Related Evidence

- Individual implementation: `sprint2/chethan/implementation/`
- Individual test cases: `sprint2/chethan/tests/SPRINT2_TEST_CASES.md`
- Individual test results: `sprint2/chethan/results/SPRINT2_TEST_RESULTS.md`
- Recorded test output: `sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`
- Individual contributions: `sprint2/chethan/contributions/SPRINT2_CONTRIBUTIONS.md`
