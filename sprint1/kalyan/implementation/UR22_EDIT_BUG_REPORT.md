# UR22 – Edit a Bug Report

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. User Story

As a project member, I want to edit bug details so that incorrect or incomplete information can be fixed.

## 2. Acceptance Criteria

- Supported fields can be updated and the changes are saved.
- Unsupported fields and non-text values are rejected.
- Title and description cannot be made blank.
- Severity and priority must remain supported values.
- Missing bugs return not found and non-members are rejected.

## 3. Implementation Details

**Implementation file:** `sprint1/kalyan/implementation/bug_editing.py`

**Main function:** `edit_bug(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary.
2. Keeps only the supported fields: title, description, reproduction steps, expected result, actual result, environment, severity and priority.
3. Rejects requests that contain no supported field.
4. Checks that every value is text and trims it.
5. Rejects a blank title or description, an unsupported severity (UR18) or an unsupported priority.
6. Checks project membership (403) and that the bug exists in the project (404).
7. Builds a parameterised UPDATE statement, sets `updated_at` and commits.

| Condition | Response status |
|---|---:|
| Invalid data, no supported field, non-text value, blank title/description, invalid severity/priority | 400 |
| User is not a project member | 403 |
| Bug not found in the project | 404 |
| Bug updated | 200 |

## 4. Shared Application Integration

The shared Flask application provides `PATCH /projects/<project_id>/bugs/<bug_id>` with the same list of editable fields and the same validation rules.

## 5. Individual Test Cases

The following tests are implemented in `sprint1/kalyan/tests/test_sprint1.py`:

| Test method | Purpose |
|---|---|
| `test_member_can_edit_bug_details` | Edit environment and priority as a member. |
| `test_blank_title_is_rejected` | Edit the title to spaces only. |
| `test_unsupported_fields_only_are_rejected` | Edit only unsupported fields. |
| `test_non_text_value_is_rejected` | Edit environment to a number. |
| `test_blank_description_is_rejected` | Edit the description to spaces only. |
| `test_non_dictionary_data_is_rejected` | Send edit data that is not a dictionary. |
| `test_invalid_priority_is_rejected` | Edit priority to `immediate`. |
| `test_missing_bug_returns_not_found` | Edit a bug ID that does not exist. |
| `test_non_member_cannot_edit_bug` | Edit a bug as a non-member. |

### 5.1 Test Results

All 9 individual UR22 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 9 |
| Passed | 9 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR22 updates supported bug fields with full validation, membership checks and not-found handling. All 9 individual UR22 tests passed.
