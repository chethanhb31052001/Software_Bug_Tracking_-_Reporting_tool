# Sprint 2 Individual Implementation - Chethan



**Module:** CO7095 Software Measurement and QA

**Sprint:** Sprint 2 (24 November – 14 December 2026)

**Assigned User Stories:** UR06, UR09 and UR10

**Implementation verification date:** 9 December 2026



## 1. Introduction



This document presents the individual implementation work for the three user stories assigned during Sprint 2:



- UR06 – Protect Account Passwords

- UR09 – List My Projects

- UR10 – Update a Project



The implementation is organised into separate Python modules under `sprint2/chethan/implementation/`.



Each module contains the core functionality associated with its assigned requirement. The implementation is accompanied by individual unit tests using Python's built-in `unittest` framework.



The corresponding functionality in the shared Flask application was also inspected to ensure consistency with the project's existing implementation.



## 2. Implementation Structure



The individual implementation files are organised as follows:



```text

sprint2/chethan/implementation/

│

├── __init__.py

├── password_security.py

├── project_access.py

├── project_management.py

│

├── UR06_PASSWORD_SECURITY.md

├── UR09_LIST_MY_PROJECTS.md

├── UR10_UPDATE_PROJECT.md

│

└── SPRINT2_IMPLEMENTATION.md

```



### 2.1 Module Responsibilities



| Python module | User story | Responsibility |

|---|---|---|

| password_security.py | UR06 | Password hashing and verification |

| project_access.py | UR09 | Retrieving projects associated with a user |

| project_management.py | UR10 | Updating project details with validation and creator permission checks |



## 3. UR06 – Protect Account Passwords



### 3.1 Requirement



The system must protect user account passwords by storing secure password hashes instead of plaintext passwords.



Password verification must allow legitimate users to authenticate while rejecting incorrect passwords.



### 3.2 Implementation File



`password_security.py`



### 3.3 Functions Implemented



The module contains two functions:



- `hash_password(password)`

- `verify_password(password, stored_hash)`



### 3.4 Password Hashing Algorithm



The implementation uses PBKDF2-HMAC-SHA256.



The hashing process includes:



1. Generate a cryptographically random 16-byte salt using `os.urandom(16)`.

2. Encode the password using UTF-8.

3. Apply PBKDF2-HMAC-SHA256 with 200,000 iterations.

4. Convert the salt and resulting password hash into hexadecimal strings.

5. Store the salt and hash together, separated by a `$` character.



The stored format is:



```text

salt_hex$password_hash_hex

```



A new random salt is generated for each password hashing operation.



### 3.5 Password Verification



The `verify_password()` function:



1. Splits the stored value into the salt and expected hash.

2. Converts the hexadecimal salt into bytes.

3. Recalculates the password hash using the same PBKDF2-HMAC-SHA256 algorithm and iteration count.

4. Compares the calculated hash against the stored hash using `hmac.compare_digest()`.



Malformed stored hash values are handled by returning `False`.



### 3.6 Security Features



| Security feature | Implementation |

|---|---|

| Password hashing | PBKDF2-HMAC-SHA256 |

| Salt generation | Random 16-byte salt |

| Iterations | 200,000 |

| Salt storage | Hexadecimal |

| Hash storage | Hexadecimal |

| Stored format | Salt and hash separated by `$` |

| Password comparison | `hmac.compare_digest()` |



### 3.7 Verification



Three individual tests were executed:



- Password is stored as a hash rather than plaintext.

- Incorrect password verification is rejected.

- Each password hashing operation generates a unique salt.



All three tests passed.



## 4. UR09 – List My Projects



### 4.1 Requirement



An authenticated user must be able to retrieve projects associated with their account.



The project list must be restricted to projects in which the user is a member.



Users must not receive projects belonging exclusively to other users.



### 4.2 Implementation File



`project_access.py`



### 4.3 Function Implemented



The module provides:



`get_user_projects(connection, user_id)`



The function accepts:



- A database connection.

- The ID of the user whose projects must be retrieved.



### 4.4 Database Query



The implementation retrieves project information by joining the `projects` and `project_members` tables.



The SQL query is:



```sql

SELECT projects.id, projects.name, projects.description,

       projects.created_by, projects.created_at

FROM projects

JOIN project_members

  ON project_members.project_id = projects.id

WHERE project_members.user_id = ?

ORDER BY projects.id

```



### 4.5 Implementation Logic



The function performs the following operations:



1. Receives the database connection and user ID.

2. Executes a parameterised SQL query.

3. Joins the projects table with the project-membership table.

4. Filters the results using the supplied user ID.

5. Orders the retrieved projects by project ID.

6. Converts the database rows into dictionaries.

7. Returns the resulting project list.



A parameterised query is used to avoid directly inserting the user ID into the SQL statement.



If the user has no associated projects, the function returns an empty list.



### 4.6 User Data Isolation



The project-membership relationship ensures that the returned results are restricted to the supplied user ID.



For example, if User 1 is associated with Projects 1 and 3, while User 2 is associated with Project 2, each user receives only their associated projects.



### 4.7 Verification



Three individual tests were executed:



- User receives only their associated projects.

- Projects are isolated between different users.

- A user without associated projects receives an empty list.



All three tests passed.



## 5. UR10 – Update a Project



### 5.1 Requirement



A project creator must be able to update project information, including its name and description.



The system must validate submitted information, prevent unauthorised updates and reject duplicate project names.



### 5.2 Implementation File



`project_management.py`



### 5.3 Function Implemented



The module provides:



`update_project(connection, project_id, user_id, data)`



The function accepts:



- A database connection.

- The project ID.

- The authenticated user's ID.

- A dictionary containing the requested project updates.



It returns a response dictionary together with an HTTP-style status code.



### 5.4 Input Validation



The function performs the following validation:



| Validation | Expected result |

|---|---|

| Input is not a dictionary | 400 – Bad Request |

| Project name is not a string | 400 – Bad Request |

| Project name is blank | 400 – Bad Request |

| Description is not a string | 400 – Bad Request |

| No update fields supplied | 400 – Bad Request |



Valid project names and descriptions are stripped of leading and trailing whitespace.



### 5.5 Project Existence and Creator Permission



Before updating the database, the function retrieves the project's creator ID.



It checks:



1. Whether the requested project exists.

2. Whether the supplied user ID matches the project's `created_by` value.



If the project does not exist, the function returns 404.



If the requesting user is not the project creator, the function returns 403.



Only the project creator is permitted to perform the update.



### 5.6 Database Update



The function dynamically constructs the SQL update assignments using the validated fields.



It executes a parameterised update statement and commits the transaction after a successful update.



If a SQLite integrity constraint is violated, such as attempting to use a duplicate project name, the transaction is rolled back and a 409 response is returned.



A successful update returns status 200 with the updated field information.



### 5.7 Verification



Seven individual tests were executed:



- Project creator successfully updates project name and description.

- Non-creator cannot update another user's project.

- Duplicate project name is rejected.

- Blank project name is rejected.

- Invalid description type is rejected.

- Empty update request is rejected.

- Nonexistent project is rejected.



All seven tests passed.



## 6. Individual Unit Testing



### 6.1 Test File



The individual Sprint 2 test suite is located at:



`sprint2/chethan/tests/test_sprint2.py`



The tests use Python's built-in `unittest` framework.



### 6.2 Test Execution Command



```powershell

python -m unittest sprint2.chethan.tests.test_sprint2 -v

```



### 6.3 Test Distribution



| User story | Test cases | Passed | Failed |

|---|---:|---:|---:|

| UR06 – Password Security | 3 | 3 | 0 |

| UR09 – List My Projects | 3 | 3 | 0 |

| UR10 – Update a Project | 7 | 7 | 0 |

| **Total** | **13** | **13** | **0** |



### 6.4 Test Execution Results



The individual test suite completed successfully.



- Total tests: 13

- Passed: 13

- Failed: 0

- Errors: 0

- Execution time: 0.337 seconds

- Overall result: PASS



The execution output is saved in:



`sprint2/chethan/results/SPRINT2_PYTHON_TEST_RUN.txt`



### 6.5 Test Environment



The individual tests use an in-memory SQLite database for project-access and project-management verification.



This allows the database operations to be tested independently without modifying the shared project's database.



Password-security tests verify the hashing and verification functions directly.



## 7. Relationship with the Shared Application



The individual modules represent the core logic for the three assigned requirements.



The corresponding shared Flask application functionality was also inspected:



| Requirement | Shared application functionality |

|---|---|

| UR06 | Password hashing and verification functions |

| UR09 | `GET /projects` |

| UR10 | `PATCH /projects/<project_id>` |



The shared application handles HTTP requests, authentication and application-level integration.



The individual modules provide separately testable implementations of the relevant core functionality.



## 8. Conclusion



The three assigned Sprint 2 user stories have corresponding individual Python implementation modules and executable unit tests.



The password-security module implements salted PBKDF2-HMAC-SHA256 hashing and password verification.



The project-access module retrieves projects associated with a specified user through the project-membership relationship.



The project-management module validates project updates, checks creator permissions and handles database integrity errors.



All 13 individual unit tests passed successfully.



The implementation modules, individual test suite and execution results are organised under the `sprint2/chethan/` directory as part of the Sprint 2 evidence.
