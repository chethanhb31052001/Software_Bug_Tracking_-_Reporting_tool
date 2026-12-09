# Sprint 1 - Individual User Stories

**Contributor:** Chethan  
**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 - Software Measurement and QA  
**Sprint:** Sprint 1  
**Sprint period:** 2 November 2026 - 23 November 2026

## 1. Overview

This document records the user stories assigned to Chethan for Sprint 1. It includes the story descriptions and acceptance criteria from the team's master requirements document.

## 2. Assigned User Stories

### UR01 - Register an Account

**User story:**

As a user, I want to register with my name, email, and password so that I can use the bug tracking tool.

**Acceptance criteria:**

- A valid registration creates an account.
- Invalid registration input is rejected.
- Registration using an already-used email address is rejected.

**Suggested story points:** 3

### UR04 - View My Profile

**User story:**

As a signed-in user, I want to retrieve my profile so that I can check my account details.

**Acceptance criteria:**

- The response contains the signed-in user's profile.
- Unauthenticated requests are rejected.

**Suggested story points:** 2

### UR05 - Update My Profile Name

**User story:**

As a signed-in user, I want to update my name so that my profile stays current.

**Acceptance criteria:**

- A non-empty name is saved.
- Blank names are rejected.
- Non-text names are rejected.

**Suggested story points:** 2

## 3. Sprint 1 Allocation Summary

| Requirement | User Story | Suggested Points |
|---|---|---:|
| UR01 | Register an account | 3 |
| UR04 | View my profile | 2 |
| UR05 | Update my profile name | 2 |
| **Total** | **3 user stories** | **7** |

**Note:** The points above are the suggested values in the master requirements document. The team's agreed Planning Poker estimates should be recorded separately in the sprint planning evidence.

## 4. Implementation and Testing Evidence

Individual implementation evidence is maintained in:

- `implementation/UR01_REGISTRATION.md`
- `implementation/UR04_VIEW_PROFILE.md`
- `implementation/UR05_UPDATE_PROFILE.md`

The individual Python implementation files are maintained in the `implementation/` folder.

Individual test cases, execution results and saved test output are maintained in the `tests/` and `results/` folders.

## 5. Scope

This document covers only the three Sprint 1 user stories assigned to Chethan. It does not represent the complete Sprint 1 work undertaken by the group.