# Sprint 2 – Assigned User Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Chethan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. UR06 – Protect Account Passwords

**User story:**

As a user, I want my password to be stored securely so that my account credentials are protected.

**Description:**

Passwords must be stored using secure salted password hashing rather than as plain text.

**Acceptance criteria:**

- Passwords are hashed using PBKDF2-HMAC-SHA256.
- A random salt is generated for each password.
- The salt and password hash are stored together.
- A correct password can be verified against its stored hash.
- An incorrect password fails verification.
- Password verification uses a constant-time comparison.

## 2. UR09 – List My Projects

**User story:**

As an authenticated user, I want to view the projects I belong to so that I can access my associated project information.

**Description:**

An authenticated user can retrieve a list of projects associated with their account.

**Acceptance criteria:**

- Authenticated users can retrieve their project list.
- Project retrieval is based on the user's membership records.
- Users only see projects they belong to.
- One user's project list does not expose another user's projects.
- An empty list is returned when the user has no associated projects.
- Project results are returned in project ID order.

## 3. UR10 – Update a Project

**User story:**

As a project creator, I want to update my project's name or description so that its information remains accurate.

**Description:**

A project creator can update valid project details while unauthorised updates and invalid data are rejected.

**Acceptance criteria:**

- The project creator can update the project name.
- The project creator can update the project description.
- Both fields can be updated in the same request.
- Only the project creator can update the project.
- An update request must contain a valid name or description.
- Blank project names are rejected.
- Descriptions must contain text.
- Duplicate project names are rejected.
- An update to a nonexistent project is rejected.
- Successful updates are saved to the database.

## 4. Implementation and Testing References

The individual implementation modules are:

- UR06: `implementation/password_security.py`
- UR09: `implementation/project_access.py`
- UR10: `implementation/project_management.py`

Individual unit tests are maintained in:

`tests/test_sprint2.py`

All 13 individual unit tests passed during verification on 9 December 2026.
