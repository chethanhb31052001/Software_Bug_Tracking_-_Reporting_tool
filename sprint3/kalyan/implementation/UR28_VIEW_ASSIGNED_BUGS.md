# UR28 – View Bugs Assigned to Me

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)

## 1. User Story

As a Developer, I want to list bugs assigned to me so that I can track my work.

## 2. Acceptance Criteria

- The response contains the bugs in the project that are assigned to me.
- An empty list is returned when no bugs are assigned to me.
- Bugs assigned to other users, or in other projects, are not returned.
- Users who are not project members cannot view the list.

## 3. Implementation Details

**Implementation file:** `sprint3/kalyan/implementation/assignment_tracking.py`

**Main function:** `list_assigned_bugs(connection, project_id, user_id)`

The function performs the following operations:

1. Checks that the requesting user is a project member (403).
2. Selects the bugs where `project_id` and `assignee_id` match the request, ordered by bug ID, using a parameterised query.
3. Returns 200 with a `bugs` list, which is empty when nothing is assigned.

Each bug in the list includes its ID, title, description, severity, priority, status, reporter, assignee and timestamps, matching the shared application's bug list.

## 4. Shared Application Integration

The shared Flask application provides `GET /projects/<project_id>/bugs/assigned-to-me`, which returns the same fields for the signed-in user.

## 5. Testing

The black-box, random-based, white-box, symbolic execution and concolic testing for this user story are recorded under issue S3-12 (#62) in `sprint3/kalyan/tests/` and `sprint3/kalyan/results/`.
