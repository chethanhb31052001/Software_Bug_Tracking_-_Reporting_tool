# Sprint 3 – Symbolic Execution

**Contributor:** Vaishnavi Morsu  
**Module:** CO7095 – Software Measurement and QA  
**Project:** Software Bug Tracking and Reporting Tool  
**Assigned User Stories:** UR36, UR38, UR39

## 1. Introduction

Symbolic execution is a software testing technique that represents program inputs using symbolic values rather than fixed concrete values.

It helps identify possible execution paths, decision conditions and potential errors within the implementation.

This document presents manual symbolic path analysis for the individual Sprint 3 implementation modules.

## 2. Objectives

- Identify possible execution paths.
- Analyse decision conditions.
- Identify valid and invalid input combinations.
- Examine authentication and validation logic.
- Verify project data isolation through representative test cases.

## 3. UR36 – Require Authentication for Protected Actions

### Function

`validate_token()`

### Symbolic Input

Let T represent the authentication token.

### Path Conditions

| Path | Symbolic Condition | Expected Output |
|---|---|---|
| P1 | T is missing | 401 – Unauthorized |
| P2 | T is provided but unrecognised | 401 – Unauthorized |
| P3 | T is recognised but expired | 401 – Unauthorized |
| P4 | T is recognised and not expired | 200 – Success |

### Representative Concrete Inputs

| Input | Expected Result |
|---|---|
| None | 401 |
| wrong-token | 401 |
| expired-token | 401 |
| valid-token | 200 |

### Evaluation

The identified paths represent successful authentication and rejection of missing, invalid and expired tokens.

## 4. UR38 – Validate API Input

### Function

`validate_bug_input()`

### Symbolic Inputs

- D = Input data
- T = Bug title
- S = Severity
- P = Priority
- E = Environment

### Path Conditions

| Path | Symbolic Condition | Expected Output |
|---|---|---|
| P1 | D is not a dictionary | 400 |
| P2 | T is missing | 400 |
| P3 | T has an invalid data type | 400 |
| P4 | S is outside permitted values | 400 |
| P5 | P is outside permitted values | 400 |
| P6 | E has an invalid data type | 400 |
| P7 | All required validation conditions are satisfied | 200 |

### Representative Concrete Inputs

| Input | Expected Result |
|---|---|
| Invalid data string | 400 |
| Missing title | 400 |
| Title = 123 | 400 |
| Severity = unknown | 400 |
| Priority = unknown | 400 |
| Environment = 123 | 400 |
| Valid bug data | 200 |

### Evaluation

The identified paths examine the rejection of invalid inputs and acceptance of correctly formatted bug information.

## 5. UR39 – Keep Project Records Separate

### Functions

- `list_project_bugs()`
- `get_bug()`
- `update_bug()`
- `add_comment()`

### Symbolic Inputs

- P = Requested project identifier
- B = Requested bug identifier
- BP = Project identifier associated with the bug

### Path Conditions

| Path | Symbolic Condition | Expected Output |
|---|---|---|
| P1 | B exists and P = BP | 200 – Success |
| P2 | B exists and P differs from BP | 404 – Not Found |
| P3 | B does not exist | 404 – Not Found |
| P4 | List records belonging to P | Project-specific records |
| P5 | Update requested for a bug belonging to another project | 404 – Not Found |

### Representative Concrete Inputs

| Project ID | Bug ID | Expected Result |
|---|---|---|
| 1 | 1 | 200 |
| 1 | 2 | 404 |
| 2 | 2 | 200 |
| 1 | 9999 | 404 |

### Evaluation

The identified paths examine whether records remain associated with their respective projects and whether cross-project operations are rejected.

## 6. Symbolic Path Analysis Summary

| User Story | Representative Paths |
|---|---:|
| UR36 | 4 |
| UR38 | 7 |
| UR39 | 5 |
| Total | 16 |

These are representative path conditions, not an exhaustive count of all feasible program paths.

## 7. Supporting Evidence

- [Individual Test Cases](SPRINT3_TEST_CASES.md)
- [Python Automated Tests](test_sprint3.py)
- [Random-Based Tests](test_random_sprint3.py)
- [White-Box Testing](WHITE_BOX_TESTING.md)
- [Implementation Modules](../implementation/)
- [Test Execution Results](../results/SPRINT3_PYTHON_TEST_RUN.txt)
- [Coverage Results](../results/SPRINT3_COVERAGE_RESULTS.txt)

## 8. Conclusion

Manual symbolic path analysis was used to identify representative execution paths for authentication, API input validation and project data isolation.

The identified conditions provide a basis for selecting concrete test inputs and examining expected program behaviour.

Automated symbolic execution using a constraint solver and full application integration verification remain unverified.