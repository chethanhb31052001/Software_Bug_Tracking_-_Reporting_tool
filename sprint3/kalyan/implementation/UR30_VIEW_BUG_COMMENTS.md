# UR30 – View Bug Comments

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)

## 1. User Story

As a project member, I want to view comments on a bug so that I can follow the discussion.

## 2. Acceptance Criteria

- Project members can retrieve the comments for an existing bug, oldest first.
- An empty list is returned when the bug has no comments.
- Missing bugs, and bugs belonging to another project, return not found.
- Users who are not project members cannot view the comments.

## 3. Implementation Details

**Implementation file:** `sprint3/kalyan/implementation/bug_comments.py`

**Main function:** `list_bug_comments(connection, project_id, bug_id, user_id)`

The function performs the following operations:

1. Checks that the requesting user is a project member (403).
2. Checks that the bug exists in the same project (404).
3. Selects the bug's comments ordered by comment ID (oldest first) using a parameterised query.
4. Returns 200 with a `comments` list containing each comment's ID, bug ID, author's user ID, text and creation time.

The project check in step 2 means comments on a bug in another project cannot be read through this project.

## 4. Shared Application Integration

The shared Flask application provides `GET /projects/<project_id>/bugs/<bug_id>/comments`, which returns the same fields.

## 5. Testing

The black-box, random-based, white-box, symbolic execution and concolic testing for this user story are recorded under issue S3-12 (#62) in `sprint3/kalyan/tests/` and `sprint3/kalyan/results/`.
