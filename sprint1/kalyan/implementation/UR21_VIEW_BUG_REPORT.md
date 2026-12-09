# UR21 – View a Bug Report

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. User Story

As a project member, I want to view one bug's details so that I can understand the report.

## 2. Acceptance Criteria

- Members can retrieve the full details of an existing bug in their project.
- A missing bug returns not found.
- A bug from another project cannot be retrieved through this project.
- Non-members cannot view bug details.

## 3. Implementation Details

**Implementation file:** `sprint1/kalyan/implementation/bug_viewing.py`

**Main function:** `get_bug(connection, project_id, bug_id, user_id)`

The function performs the following operations:

1. Checks that the user is a member of the project; otherwise returns 403.
2. Selects the bug using both the bug ID **and** the project ID, so a bug from another project cannot be read through this project.
3. Returns 404 when no matching bug exists.
4. Returns all bug fields, including reproduction steps, expected and actual results, environment, severity, priority and status.

## 4. Shared Application Integration

The shared Flask application provides `GET /projects/<project_id>/bugs/<bug_id>`, which also selects the bug by both bug ID and project ID.

## 5. Individual Test Cases

The following tests are implemented in `sprint1/kalyan/tests/test_sprint1.py`:

| Test method | Purpose |
|---|---|
| `test_member_can_view_bug_details` | View an existing bug as a member. |
| `test_missing_bug_returns_not_found` | View a bug ID that does not exist. |
| `test_bug_from_another_project_returns_not_found` | View another project's bug through this project. |
| `test_non_member_cannot_view_bug_details` | View a bug as a non-member. |

### 5.1 Test Results

All 4 individual UR21 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 4 |
| Passed | 4 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR21 returns full bug details for members and prevents access to missing bugs and bugs from other projects. All 4 individual UR21 tests passed.
