# UR14 – Submit a Bug Report

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. User Story

As a Reporter, I want to submit a bug report so that the team can investigate it.

## 2. Acceptance Criteria

- A project member can submit a bug report with a non-empty title and description.
- Blank or non-text titles and descriptions are rejected.
- Optional report fields (reproduction steps, expected result, actual result, environment) must be text.
- A user who is not a project member cannot submit a bug report.
- A new bug report starts with the status `new`.

## 3. Implementation Details

**Implementation file:** `sprint1/kalyan/implementation/bug_reporting.py`

**Main function:** `create_bug(connection, project_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary.
2. Checks that the title and description are text and not blank, and removes surrounding spaces.
3. Validates the severity (UR18) and priority against the supported values; severity defaults to `medium` and priority to `normal`.
4. Checks that `reproduction_steps`, `expected_result`, `actual_result` and `environment` are text, and trims them.
5. Checks that the user is a member of the project.
6. Inserts the bug with a parameterised SQL statement and commits the transaction.
7. Returns the new bug with status `new`.

| Condition | Response status |
|---|---:|
| Data is not a dictionary | 400 |
| Title or description blank or not text | 400 |
| Unsupported severity or priority | 400 |
| Optional field is not text | 400 |
| User is not a project member | 403 |
| Bug created | 201 |

## 4. Shared Application Integration

The shared Flask application provides `POST /projects/<project_id>/bugs`. The shared route handles Bearer-token authentication before calling the same validation steps.

**Defect DEF-01 found in the shared route:** the shared `create_bug()` did not check the type of the optional fields. Sending `reproduction_steps` as a list, object or `null` caused a database error and an HTTP 500 response instead of 400. The individual module includes the fix (step 4 above), and `test_non_text_optional_fields_are_rejected` confirms it. The same fix is recommended for the shared route.

## 5. Individual Test Cases

The following tests are implemented in `sprint1/kalyan/tests/test_sprint1.py`:

| Test method | Purpose |
|---|---|
| `test_member_can_submit_bug_report` | Submit a valid bug report as a project member. |
| `test_full_bug_report_details_are_stored` | Submit a report with all fields and surrounding spaces. |
| `test_blank_title_or_description_is_rejected` | Submit a blank title, then a blank description. |
| `test_non_text_title_is_rejected` | Submit a numeric title. |
| `test_non_dictionary_data_is_rejected` | Submit data that is not a dictionary. |
| `test_non_text_optional_fields_are_rejected` | Submit reproduction steps as a list, object, `None` and number (defect DEF-01). |
| `test_unsupported_priority_is_rejected` | Submit an unsupported priority value. |
| `test_non_member_cannot_submit_bug_report` | Submit a report as a non-member. |

### 5.1 Test Results

All 8 individual UR14 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 8 |
| Passed | 8 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR14 provides bug report submission with input validation, membership checks and safe database storage. The individual implementation also fixes defect DEF-01. All 8 individual UR14 tests passed.
