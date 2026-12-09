# Sprint 1 – Assigned User Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. Introduction

This document records the five user stories assigned for my individual Sprint 1 work:

- UR14 – Submit a Bug Report
- UR18 – Set Bug Severity
- UR20 – View Project Bugs
- UR21 – View a Bug Report
- UR22 – Edit a Bug Report

Each user story includes its description, acceptance criteria and corresponding implementation and test evidence.

## 2. UR14 – Submit a Bug Report

**User Story ID:** UR14
**Title:** Submit a Bug Report

**User Story:**

As a Reporter, I want to submit a bug report so that the team can investigate it.

### Acceptance Criteria

1. A project member can submit a bug report with a non-empty title and description.
2. Blank or non-text titles and descriptions are rejected.
3. Optional report fields (reproduction steps, expected result, actual result, environment) must be text.
4. A user who is not a project member cannot submit a bug report.
5. A new bug report starts with the status `new`.

**Implementation Evidence:**

`sprint1/kalyan/implementation/bug_reporting.py`

**Test Evidence:**

- `test_member_can_submit_bug_report`
- `test_full_bug_report_details_are_stored`
- `test_blank_title_or_description_is_rejected`
- `test_non_text_title_is_rejected`
- `test_non_dictionary_data_is_rejected`
- `test_non_text_optional_fields_are_rejected`
- `test_unsupported_priority_is_rejected`
- `test_non_member_cannot_submit_bug_report`

## 3. UR18 – Set Bug Severity

**User Story ID:** UR18
**Title:** Set Bug Severity

**User Story:**

As a Reporter, I want to select a severity so that the impact of a bug is recorded.

### Acceptance Criteria

1. Only the supported severities `low`, `medium`, `high` and `critical` are accepted.
2. The severity defaults to `medium` when none is supplied.
3. Unsupported severity values are rejected when submitting and when editing a bug.

**Implementation Evidence:**

`sprint1/kalyan/implementation/bug_reporting.py`

**Test Evidence:**

- `test_every_supported_severity_is_accepted`
- `test_severity_defaults_to_medium`
- `test_unsupported_severity_is_rejected`
- `test_severity_can_be_changed_to_supported_value`
- `test_severity_cannot_be_changed_to_unsupported_value`

## 4. UR20 – View Project Bugs

**User Story ID:** UR20
**Title:** View Project Bugs

**User Story:**

As a project member, I want to list the project's bug reports so that I can review its work.

### Acceptance Criteria

1. Project members can retrieve the bug list for their project.
2. The list contains only bugs belonging to the requested project.
3. A project without bugs returns an empty list.
4. Non-members cannot retrieve the list.

**Implementation Evidence:**

`sprint1/kalyan/implementation/bug_viewing.py`

**Test Evidence:**

- `test_member_can_list_project_bugs`
- `test_bug_list_excludes_other_projects`
- `test_project_without_bugs_returns_empty_list`
- `test_non_member_cannot_list_project_bugs`

## 5. UR21 – View a Bug Report

**User Story ID:** UR21
**Title:** View a Bug Report

**User Story:**

As a project member, I want to view one bug's details so that I can understand the report.

### Acceptance Criteria

1. Members can retrieve the full details of an existing bug in their project.
2. A missing bug returns not found.
3. A bug from another project cannot be retrieved through this project.
4. Non-members cannot view bug details.

**Implementation Evidence:**

`sprint1/kalyan/implementation/bug_viewing.py`

**Test Evidence:**

- `test_member_can_view_bug_details`
- `test_missing_bug_returns_not_found`
- `test_bug_from_another_project_returns_not_found`
- `test_non_member_cannot_view_bug_details`

## 6. UR22 – Edit a Bug Report

**User Story ID:** UR22
**Title:** Edit a Bug Report

**User Story:**

As a project member, I want to edit bug details so that incorrect or incomplete information can be fixed.

### Acceptance Criteria

1. Supported fields can be updated and the changes are saved.
2. Unsupported fields and non-text values are rejected.
3. Title and description cannot be made blank.
4. Severity and priority must remain supported values.
5. Missing bugs return not found and non-members are rejected.

**Implementation Evidence:**

`sprint1/kalyan/implementation/bug_editing.py`

**Test Evidence:**

- `test_member_can_edit_bug_details`
- `test_blank_title_is_rejected`
- `test_unsupported_fields_only_are_rejected`
- `test_non_text_value_is_rejected`
- `test_blank_description_is_rejected`
- `test_non_dictionary_data_is_rejected`
- `test_invalid_priority_is_rejected`
- `test_missing_bug_returns_not_found`
- `test_non_member_cannot_edit_bug`

## 7. Sprint 1 Allocation and Test Summary

| Requirement | User story | Story points |
|---|---|---:|
| UR14 | Submit a bug report | 3 |
| UR18 | Set bug severity | 2 |
| UR20 | View project bugs | 2 |
| UR21 | View a bug report | 2 |
| UR22 | Edit a bug report | 3 |
| **Total** | **5 user stories** | **12** |

The five assigned user stories are covered by 30 individual unit tests.

| User story | Test cases | Passed | Failed |
|---|---:|---:|---:|
| UR14 – Submit a Bug Report | 8 | 8 | 0 |
| UR18 – Set Bug Severity | 5 | 5 | 0 |
| UR20 – View Project Bugs | 4 | 4 | 0 |
| UR21 – View a Bug Report | 4 | 4 | 0 |
| UR22 – Edit a Bug Report | 9 | 9 | 0 |
| **Total** | **30** | **30** | **0** |

**Test execution date:** 9 December 2026
**Overall result:** PASS

## 8. Related Evidence

- Individual implementation: `sprint1/kalyan/implementation/`
- Individual test cases: `sprint1/kalyan/tests/SPRINT1_TEST_CASES.md`
- Individual test results: `sprint1/kalyan/results/SPRINT1_TEST_RESULTS.md`
- Recorded test output: `sprint1/kalyan/results/SPRINT1_PYTHON_TEST_RUN.txt`
- Individual contributions: `sprint1/kalyan/contributions/SPRINT1_CONTRIBUTIONS.md`
