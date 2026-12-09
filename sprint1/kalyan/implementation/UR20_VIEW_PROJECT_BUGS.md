# UR20 – View Project Bugs

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 1 (2–23 November 2026)

## 1. User Story

As a project member, I want to list the project's bug reports so that I can review its work.

## 2. Acceptance Criteria

- Project members can retrieve the bug list for their project.
- The list contains only bugs belonging to the requested project.
- A project without bugs returns an empty list.
- Non-members cannot retrieve the list.

## 3. Implementation Details

**Implementation file:** `sprint1/kalyan/implementation/bug_viewing.py`

**Main function:** `list_project_bugs(connection, project_id, user_id)`

The function performs the following operations:

1. Checks that the user is a member of the project; otherwise returns 403.
2. Runs a parameterised query that selects only bugs with the requested `project_id`.
3. Orders the bugs by ID and returns them as a list of dictionaries.
4. Returns an empty list when the project has no bugs.

## 4. Shared Application Integration

The shared Flask application provides `GET /projects/<project_id>/bugs`. The shared route handles Bearer-token authentication and then applies the same membership check and project filter.

## 5. Individual Test Cases

The following tests are implemented in `sprint1/kalyan/tests/test_sprint1.py`:

| Test method | Purpose |
|---|---|
| `test_member_can_list_project_bugs` | List bugs as a project member. |
| `test_bug_list_excludes_other_projects` | List bugs when another project also has bugs. |
| `test_project_without_bugs_returns_empty_list` | List bugs for a project with no bugs. |
| `test_non_member_cannot_list_project_bugs` | List bugs as a non-member. |

### 5.1 Test Results

All 4 individual UR20 tests passed during execution on 9 December 2026.

| Result | Count |
|---|---:|
| Tests executed | 4 |
| Passed | 4 |
| Failed | 0 |
| Errors | 0 |

**Overall result:** PASS

## 6. Conclusion

UR20 lists a project's bugs for members only, without including other projects' bugs. All 4 individual UR20 tests passed.
