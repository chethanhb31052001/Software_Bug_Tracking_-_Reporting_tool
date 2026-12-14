# UR27 – Clear a Bug Assignment

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)

## 1. User Story

As a Project Manager, I want to clear a bug's assignment so that it can be reassigned.

## 2. Acceptance Criteria

- The bug's assignee can be set to null.
- Only `null` is accepted for clearing; assigning a user remains UR26.
- Missing bugs, and bugs belonging to another project, return not found.
- Users who are not project members cannot clear an assignment.

## 3. Implementation Details

**Implementation file:** `sprint3/kalyan/implementation/assignment_tracking.py`

**Main function:** `clear_bug_assignment(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary (400).
2. Checks that `assignee_id` is present (400) and is `null` (400 otherwise).
3. Checks that the requesting user is a project member (403).
4. Checks that the bug exists in the same project (404).
5. Sets `assignee_id` to `NULL` and updates `updated_at` with a parameterised UPDATE statement, then commits.
6. Returns 200 with the bug ID, `assignee_id: null` and the previous assignee ID.

Clearing an assignment that is already empty is accepted and returns `previous_assignee_id: null`, so the request can safely be repeated.

**Role note:** the story names the Project Manager role. As with UR26 (review item R-K05), the shared application lets any project member change an assignment, so this function checks project membership only.

## 4. Shared Application Integration

The shared Flask application provides `PATCH /projects/<project_id>/bugs/<bug_id>/assignee`. Sending `{"assignee_id": null}` clears the assignment with the same membership and bug checks.

## 5. Testing

The black-box, random-based, white-box, symbolic execution and concolic testing for this user story are recorded under issue S3-12 (#62) in `sprint3/kalyan/tests/` and `sprint3/kalyan/results/`.
