# UR29 – Add a Comment to a Bug

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)

## 1. User Story

As a project member, I want to comment on a bug so that I can share investigation notes.

## 2. Acceptance Criteria

- A project member can add a non-empty comment to an existing bug in the project.
- Comment text that is missing, blank or not text is rejected.
- Missing bugs, and bugs belonging to another project, return not found.
- Users who are not project members cannot comment.

## 3. Implementation Details

**Implementation file:** `sprint3/kalyan/implementation/bug_comments.py`

**Main function:** `add_bug_comment(connection, project_id, bug_id, user_id, data)`

The function performs the following operations:

1. Checks that the request data is a dictionary (400).
2. Checks that `comment_text` is text that is not blank after surrounding spaces are removed (400).
3. Checks that the requesting user is a project member (403).
4. Checks that the bug exists in the same project (404).
5. Saves the trimmed comment with the bug ID and author's user ID using a parameterised INSERT statement, then commits.
6. Returns 201 with the new comment ID, bug ID, user ID and comment text.

## 4. Shared Application Integration

The shared Flask application provides `POST /projects/<project_id>/bugs/<bug_id>/comments` with the same validation and checks.

## 5. Testing

The black-box, random-based, white-box, symbolic execution and concolic testing for this user story are recorded under issue S3-12 (#62) in `sprint3/kalyan/tests/` and `sprint3/kalyan/results/`.
