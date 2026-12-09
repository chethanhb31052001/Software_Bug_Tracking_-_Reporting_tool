# Sprint 1 – Test Execution Results

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. Introduction

This document records the testing evidence for the five user stories assigned during Sprint 1:

- UR14 – Submit a Bug Report
- UR18 – Set Bug Severity
- UR20 – View Project Bugs
- UR21 – View a Bug Report
- UR22 – Edit a Bug Report

The results are recorded separately for the individual Python implementation modules and the shared Flask application.

## 2. Individual Unit Test Execution

**Test file:** `sprint1/kalyan/tests/test_sprint1.py`
**Test framework:** Python `unittest`
**Execution date:** 9 December 2026

**Command:**

`python -m unittest sprint1.kalyan.tests.test_sprint1 -v`

### 2.1 Results by User Story

| User story | Tests executed | Passed | Failed | Errors |
|---|---:|---:|---:|---:|
| UR14 – Submit a Bug Report | 8 | 8 | 0 | 0 |
| UR18 – Set Bug Severity | 5 | 5 | 0 | 0 |
| UR20 – View Project Bugs | 4 | 4 | 0 | 0 |
| UR21 – View a Bug Report | 4 | 4 | 0 | 0 |
| UR22 – Edit a Bug Report | 9 | 9 | 0 | 0 |
| **Total** | **30** | **30** | **0** | **0** |

**Execution time:** 0.005 seconds
**Overall result:** PASS

### 2.2 Individual Test Coverage

**UR14 – Submit a Bug Report**

- Submit a valid bug report as a project member.
- Submit a report with all fields and surrounding spaces.
- Submit a blank title, then a blank description.
- Submit a numeric title.
- Submit data that is not a dictionary.
- Submit reproduction steps as a list, object, `None` and number (defect DEF-01).
- Submit an unsupported priority value.
- Submit a report as a non-member.

**UR18 – Set Bug Severity**

- Submit one bug for each of `low`, `medium`, `high`, `critical`.
- Submit a bug without a severity.
- Submit `extreme`, `HIGH`, an empty value and a number.
- Edit severity to `critical`.
- Edit severity to `blocker`.

**UR20 – View Project Bugs**

- List bugs as a project member.
- List bugs when another project also has bugs.
- List bugs for a project with no bugs.
- List bugs as a non-member.

**UR21 – View a Bug Report**

- View an existing bug as a member.
- View a bug ID that does not exist.
- View another project's bug through this project.
- View a bug as a non-member.

**UR22 – Edit a Bug Report**

- Edit environment and priority as a member.
- Edit the title to spaces only.
- Edit only unsupported fields.
- Edit environment to a number.
- Edit the description to spaces only.
- Send edit data that is not a dictionary.
- Edit priority to `immediate`.
- Edit a bug ID that does not exist.
- Edit a bug as a non-member.

### 2.3 Execution Output

The recorded individual test execution output is saved in:

`sprint1/kalyan/results/SPRINT1_PYTHON_TEST_RUN.txt`

## 3. Defect Found During Testing

| ID | User story | Description | Before fix | After fix |
|---|---|---|---|---|
| DEF-01 | UR14 | The shared Flask `create_bug()` route did not check the type of `reproduction_steps`, `expected_result`, `actual_result` or `environment`. A list, object or `null` value caused a database error. | HTTP 500 (server error) | HTTP 400 with "<field> must be text." in the individual module |

**Verification:** `test_non_text_optional_fields_are_rejected` passes against the individual module. Against the unmodified shared route, the same input returned HTTP 500. The fix is recommended for the shared route.

## 4. Shared Flask Application Test Execution

**Test file:** `test_main.py`
**Command:** `python -m unittest test_main -v`
**Execution date:** 9 December 2026

| Result | Count |
|---|---:|
| Total tests executed | 49 |
| Passed | 49 |
| Failed | 0 |
| Errors | 0 |

The relevant shared tests for my Sprint 1 stories are `test_project_member_can_submit_bug`, `test_non_member_cannot_submit_bug`, `test_bug_creation_validation_cases`, `test_bug_creation_rejects_invalid_severity`, `test_project_member_can_list_bugs`, `test_member_can_view_and_edit_bug_details`, `test_bug_edit_rejects_empty_title`, `test_bug_edit_rejects_unknown_fields` and `test_bug_edit_validation_cases`.

These are two separate test executions. Their results are reported independently.

## 5. Conclusion

All 30 individual unit tests for UR14, UR18, UR20, UR21 and UR22 passed on 9 December 2026. One defect (DEF-01) was found in the shared route and fixed in the individual implementation.
