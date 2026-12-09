# UR23 – Prevent Duplicate Open Bug Reports

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)

## 1. User Story

As a project member, I want the tool to identify duplicate open bug titles so that duplicate work is reduced.

## 2. Acceptance Criteria

- A duplicate open title in the same project is rejected and the existing bug ID is returned.
- The comparison ignores letter case and surrounding spaces.
- Resolved or closed bugs do not count as open duplicates.
- The same title may be used in a different project.

## 3. Implementation Details

**Implementation file:** `sprint2/kalyan/implementation/duplicate_detection.py`

**Main function:** `create_bug_without_duplicates(connection, project_id, user_id, data)`

The module provides two functions:

- `find_open_duplicate(connection, project_id, title)` searches the project for a bug with the same title, ignoring letter case and surrounding spaces, and ignoring bugs whose status is `resolved` or `closed`. It returns the existing bug ID or `None`.
- `create_bug_without_duplicates(connection, project_id, user_id, data)` calls `find_open_duplicate()` first. If a duplicate exists it returns status 409 with `duplicate_bug_id`; otherwise it submits the bug using the Sprint 1 `create_bug()` function (UR14), so all UR14 validation still applies.

## 4. Shared Application Integration

The shared Flask application performs the same duplicate check inside `POST /projects/<project_id>/bugs` before inserting a bug.

## 5. Individual Test Cases

The following tests are implemented in `sprint2/kalyan/tests/test_sprint2.py`:

| Test method | Purpose |
|---|---|
| `test_duplicate_open_title_is_rejected` | Submit the same title while the first bug is open. |
| `test_duplicate_check_ignores_case_and_spaces` | Submit the same title in capitals with spaces. |
| `test_resolved_bug_title_can_be_reused` | Submit the title of a resolved bug. |
| `test_closed_bug_title_can_be_reused` | Submit the title of a closed bug. |
| `test_same_title_is_allowed_in_another_project` | Submit the same title in a different project. |
| `test_no_duplicate_returns_none` | Check a title that has no match. |
| `test_blank_or_non_text_title_is_not_a_duplicate` | Check a blank, `None` and numeric title. |
| `test_invalid_bug_data_is_still_rejected` | Submit data that is not a dictionary. |

### 5.1 Test Results

All 8 individual UR23 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 8 |
| Passed | 8 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR23 prevents duplicate open bug titles within a project while allowing reuse of resolved or closed titles. All 8 individual UR23 tests passed.
