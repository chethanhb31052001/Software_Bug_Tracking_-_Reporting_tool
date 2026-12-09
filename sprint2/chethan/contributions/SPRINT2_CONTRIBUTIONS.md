# Sprint 2 – Individual Contributions

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Evidence verification date:** 9 December 2026

## 1. Assigned User Stories

My assigned Sprint 2 requirements were:

- UR06 – Protect Account Passwords.
- UR09 – List My Projects.
- UR10 – Update a Project.

## 2. Individual Implementation Contributions

Prepared individual Python implementation modules for the three assigned user stories.

### UR06 – Password Security

**File:** `sprint2/chethan/implementation/password_security.py`

- Implemented password hashing using PBKDF2-HMAC-SHA256.
- Generated a random 16-byte salt for each password.
- Used 200,000 PBKDF2 iterations.
- Stored the salt and password hash in hexadecimal format.
- Implemented password verification using `hmac.compare_digest`.

### UR09 – List My Projects

**File:** `sprint2/chethan/implementation/project_access.py`

- Implemented project retrieval for a specified user.
- Used a parameterised SQL query joining `projects` and `project_members`.
- Filtered results using the user's ID.
- Returned project records as dictionaries.
- Ordered the retrieved projects by project ID.

### UR10 – Update a Project

**File:** `sprint2/chethan/implementation/project_management.py`

- Implemented project name and description updates.
- Added input validation for update requests.
- Checked whether the requested project exists.
- Enforced creator-based update permissions.
- Handled duplicate project names using SQLite integrity-error handling.
- Returned appropriate response data and status codes.

## 3. Individual Testing Contributions

**Test file:** `sprint2/chethan/tests/test_sprint2.py`

Created individual unit tests using Python's `unittest` framework.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR06 – Password Security | 3 | 3 | 0 |
| UR09 – List My Projects | 3 | 3 | 0 |
| UR10 – Update a Project | 7 | 7 | 0 |
| **Total** | **13** | **13** | **0** |

The tests cover password hashing and verification, project membership isolation, project updates, input validation, duplicate-name rejection and creator permissions.

**Execution command:**

```powershell
python -m unittest sprint2.chethan.tests.test_sprint2 -v
```

**Result:** 13 passed, 0 failed and 0 errors.

The execution output is saved in:

`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`

## 4. Shared Application Testing Contribution

Strengthened the shared project-list test:

`test_member_can_view_project_and_project_list`

The test verifies project visibility isolation between two users, ensuring that each user can retrieve their own associated projects without seeing the other user's projects.

The strengthened test passed individually.

Relevant shared application tests also cover password authentication, password storage, project listing, project updates, duplicate project names and update validation.

The full shared application test suite was executed on 4 December 2026.

**Command:**

```powershell
python -m unittest test_main -v
```

**Results:**

- Total tests: 50
- Passed: 50
- Failed: 0
- Errors: 0
- Execution time: 8.062 seconds

## 5. Documentation Contributions

Prepared and maintained the following Sprint 2 evidence documents:

- `implementation/SPRINT2_IMPLEMENTATION.md`
- `implementation/UR06_PASSWORD_SECURITY.md`
- `implementation/UR09_LIST_MY_PROJECTS.md`
- `implementation/UR10_UPDATE_PROJECT.md`
- `tests/SPRINT2_TEST_CASES.md`
- `results/SPRINT2_TEST_RESULTS.md`
- `user_stories/SPRINT2_USER_STORIES.md`
- `contributions/SPRINT2_CONTRIBUTIONS.md`

## 6. Conclusion

Completed the individual implementation modules and unit tests for UR06, UR09 and UR10.

All 13 individual unit tests passed. The strengthened shared project-list test also passed, and the shared application test suite recorded 50 successful tests.

The implementation, testing and documentation evidence is organised under `sprint2/chethan/`.
