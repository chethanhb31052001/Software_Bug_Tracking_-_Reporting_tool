# Sprint 1 – Individual Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)
**Test execution date:** 9 December 2026
**Test framework:** Python `unittest`

## 1. Introduction

This document describes the individual unit test cases prepared for the five assigned Sprint 1 user stories:

- UR14 – Submit a Bug Report
- UR18 – Set Bug Severity
- UR20 – View Project Bugs
- UR21 – View a Bug Report
- UR22 – Edit a Bug Report

The tests are implemented in `sprint1/kalyan/tests/test_sprint1.py` and use Python's `unittest` framework with an in-memory SQLite database.

## 2. UR14 – Submit a Bug Report

**Implementation module:** `sprint1/kalyan/implementation/bug_reporting.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR14-TC01 | `test_member_can_submit_bug_report` | Submit a valid bug report as a project member. | Bug created with status `new`; status 201. |
| UR14-TC02 | `test_full_bug_report_details_are_stored` | Submit a report with all fields and surrounding spaces. | All fields stored and trimmed; status 201. |
| UR14-TC03 | `test_blank_title_or_description_is_rejected` | Submit a blank title, then a blank description. | Both rejected; status 400. |
| UR14-TC04 | `test_non_text_title_is_rejected` | Submit a numeric title. | Rejected; status 400. |
| UR14-TC05 | `test_non_dictionary_data_is_rejected` | Submit data that is not a dictionary. | Rejected; status 400. |
| UR14-TC06 | `test_non_text_optional_fields_are_rejected` | Submit reproduction steps as a list, object, `None` and number (defect DEF-01). | Each rejected; status 400; no bug stored. |
| UR14-TC07 | `test_unsupported_priority_is_rejected` | Submit an unsupported priority value. | Rejected; status 400. |
| UR14-TC08 | `test_non_member_cannot_submit_bug_report` | Submit a report as a non-member. | Rejected; status 403. |

## 3. UR18 – Set Bug Severity

**Implementation module:** `sprint1/kalyan/implementation/bug_reporting.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR18-TC01 | `test_every_supported_severity_is_accepted` | Submit one bug for each of `low`, `medium`, `high`, `critical`. | All accepted; status 201. |
| UR18-TC02 | `test_severity_defaults_to_medium` | Submit a bug without a severity. | Severity is `medium`; status 201. |
| UR18-TC03 | `test_unsupported_severity_is_rejected` | Submit `extreme`, `HIGH`, an empty value and a number. | Each rejected; status 400. |
| UR18-TC04 | `test_severity_can_be_changed_to_supported_value` | Edit severity to `critical`. | Change saved; status 200. |
| UR18-TC05 | `test_severity_cannot_be_changed_to_unsupported_value` | Edit severity to `blocker`. | Rejected; status 400. |

## 4. UR20 – View Project Bugs

**Implementation module:** `sprint1/kalyan/implementation/bug_viewing.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR20-TC01 | `test_member_can_list_project_bugs` | List bugs as a project member. | Both project bugs returned in ID order; status 200. |
| UR20-TC02 | `test_bug_list_excludes_other_projects` | List bugs when another project also has bugs. | Other project's bug not included. |
| UR20-TC03 | `test_project_without_bugs_returns_empty_list` | List bugs for a project with no bugs. | Empty list; status 200. |
| UR20-TC04 | `test_non_member_cannot_list_project_bugs` | List bugs as a non-member. | Rejected; status 403. |

## 5. UR21 – View a Bug Report

**Implementation module:** `sprint1/kalyan/implementation/bug_viewing.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR21-TC01 | `test_member_can_view_bug_details` | View an existing bug as a member. | Full details returned; status 200. |
| UR21-TC02 | `test_missing_bug_returns_not_found` | View a bug ID that does not exist. | Status 404. |
| UR21-TC03 | `test_bug_from_another_project_returns_not_found` | View another project's bug through this project. | Status 404. |
| UR21-TC04 | `test_non_member_cannot_view_bug_details` | View a bug as a non-member. | Rejected; status 403. |

## 6. UR22 – Edit a Bug Report

**Implementation module:** `sprint1/kalyan/implementation/bug_editing.py`

| Test ID | Test method | Test objective | Expected result |
|---|---|---|---|
| UR22-TC01 | `test_member_can_edit_bug_details` | Edit environment and priority as a member. | Changes saved and trimmed; status 200. |
| UR22-TC02 | `test_blank_title_is_rejected` | Edit the title to spaces only. | Rejected; status 400. |
| UR22-TC03 | `test_unsupported_fields_only_are_rejected` | Edit only unsupported fields. | Rejected; status 400. |
| UR22-TC04 | `test_non_text_value_is_rejected` | Edit environment to a number. | Rejected; status 400. |
| UR22-TC05 | `test_blank_description_is_rejected` | Edit the description to spaces only. | Rejected; status 400. |
| UR22-TC06 | `test_non_dictionary_data_is_rejected` | Send edit data that is not a dictionary. | Rejected; status 400. |
| UR22-TC07 | `test_invalid_priority_is_rejected` | Edit priority to `immediate`. | Rejected; status 400. |
| UR22-TC08 | `test_missing_bug_returns_not_found` | Edit a bug ID that does not exist. | Status 404. |
| UR22-TC09 | `test_non_member_cannot_edit_bug` | Edit a bug as a non-member. | Rejected; status 403. |

## 7. Test Execution Summary

The individual test module was executed using:

```powershell
python -m unittest sprint1.kalyan.tests.test_sprint1 -v
```

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR14 – Submit a Bug Report | 8 | 8 | 0 |
| UR18 – Set Bug Severity | 5 | 5 | 0 |
| UR20 – View Project Bugs | 4 | 4 | 0 |
| UR21 – View a Bug Report | 4 | 4 | 0 |
| UR22 – Edit a Bug Report | 9 | 9 | 0 |
| **Total** | **30** | **30** | **0** |

**Execution date:** 9 December 2026
**Overall result:** PASS

## 8. Test Evidence

The individual test implementation is available in:

`sprint1/kalyan/tests/test_sprint1.py`

The recorded execution output is available in:

`sprint1/kalyan/results/SPRINT1_PYTHON_TEST_RUN.txt`
