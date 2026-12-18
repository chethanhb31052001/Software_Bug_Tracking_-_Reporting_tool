# Sprint 1 - Individual User Stories

**Contributor:** Vaishnavi Morsu\
**Project:** Software Bug Tracking and Reporting Tool\
**Module:** CO7095 - Software Measurement and QA\
**Sprint:** Sprint 1\
**Sprint period:** 2 November 2026 - 23 November 2026

## 1. Overview

This document records the user stories assigned to Vaishnavi Morsu for Sprint 1. It includes the story descriptions and acceptance criteria from the team's master requirements document.

## 2. Assigned User Stories

### UR03 - Sign Out

**User story:**

As a signed-in user, I want to sign out so that my access token can no longer be used.

**Acceptance criteria:**

- A valid access token is revoked.
- Unknown or already revoked tokens are rejected.

**Agreed story points:** 2

### UR07 - Create a Project

**User story:**

As a Project Manager, I want to create a project so that bugs can be organised by project.

**Acceptance criteria:**

- A valid project is created.
- The project creator automatically becomes a project member.
- Duplicate project names are rejected.

**Agreed story points:** 3

### UR12 - List Project Members

**User story:**

As a project member, I want to see the project's members so that I know who is involved.

**Acceptance criteria:**

- Project members can retrieve the list of project members.
- Users who are not members of the project cannot retrieve the membership list.

**Agreed story points:** 2

## 3. Sprint 1 Allocation Summary

| **Requirement** | **User Story** | **Agreed Points** |
|---|---|---:|
| UR03 | Sign Out | 2 |
| UR07 | Create a Project | 3 |
| UR12 | List Project Members | 2 |
| **Total** | **3 user stories** | **7** |

**Note:** The points above represent the team's agreed Planning Poker estimates recorded in the sprint planning evidence.

## 4. Implementation and Testing Evidence

Individual implementation evidence is maintained in:

- [UR03 - Sign Out](../implementation/UR03_Implementation.md)
- [UR07 - Create a Project](../implementation/UR07_Implementation.md)
- [UR12 - List Project Members](../implementation/UR12_Implementation.md)

The individual Python implementation files are maintained in the implementation folder:

- [UR03 Python Implementation](../implementation/UR03_Implementation.py)
- [UR07 Python Implementation](../implementation/UR07_Implementation.py)
- [UR12 Python Implementation](../implementation/UR12_Implementation.py)

Individual test cases and execution results are maintained in the tests and results folders.

- [Sprint 1 Individual Test Cases](../tests/SPRINT1_TEST_CASES.md)
- [Sprint 1 Test Execution Results](../results/SPRINT1_TEST_RESULTS.md)
- [Sprint 1 Individual Contributions](../contributions/SPRINT1_INDIVIDUAL_CONTRIBUTIONS.md)

## 5. Scope

This document covers only the three Sprint 1 user stories assigned to Vaishnavi Morsu. It does not represent the complete Sprint 1 work undertaken by the group.

