# Sprint 3 – Assigned User Stories

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)

## 1. Introduction

This document records the four user stories assigned for my individual Sprint 3 work (issue S3-11, #61):

- UR27 – Clear a Bug Assignment
- UR28 – View Bugs Assigned to Me
- UR29 – Add a Comment to a Bug
- UR30 – View Bug Comments

## 2. UR27 – Clear a Bug Assignment

**User Story ID:** UR27
**Story points:** 2

**User Story:** As a Project Manager, I want to clear a bug's assignment so that it can be reassigned.

### Acceptance Criteria

1. The bug's assignee can be set to null.
2. Values other than null are rejected; assigning a user remains UR26.
3. Missing bugs, and bugs in another project, return not found.
4. Users who are not project members cannot clear an assignment.

## 3. UR28 – View Bugs Assigned to Me

**User Story ID:** UR28
**Story points:** 2

**User Story:** As a Developer, I want to list bugs assigned to me so that I can track my work.

### Acceptance Criteria

1. The response contains the bugs in the project that are assigned to me.
2. An empty list is returned when none are assigned.
3. Bugs assigned to other users or in other projects are not returned.
4. Users who are not project members cannot view the list.

## 4. UR29 – Add a Comment to a Bug

**User Story ID:** UR29
**Story points:** 3

**User Story:** As a project member, I want to comment on a bug so that I can share investigation notes.

### Acceptance Criteria

1. A project member can add a non-empty comment to an existing bug in the project.
2. Missing, blank or non-text comment text is rejected.
3. Missing bugs, and bugs in another project, return not found.
4. Users who are not project members cannot comment.

## 5. UR30 – View Bug Comments

**User Story ID:** UR30
**Story points:** 2

**User Story:** As a project member, I want to view comments on a bug so that I can follow the discussion.

### Acceptance Criteria

1. Members can retrieve the comments for an existing bug, oldest first.
2. An empty list is returned when there are no comments.
3. Missing bugs, and bugs in another project, return not found.
4. Users who are not project members cannot view the comments.

## 6. Summary

| Requirement | User story | Story points | Implementation |
|---|---|---:|---|
| UR27 | Clear a bug assignment | 2 | `assignment_tracking.py` – `clear_bug_assignment()` |
| UR28 | View bugs assigned to me | 2 | `assignment_tracking.py` – `list_assigned_bugs()` |
| UR29 | Add a comment to a bug | 3 | `bug_comments.py` – `add_bug_comment()` |
| UR30 | View bug comments | 2 | `bug_comments.py` – `list_bug_comments()` |
| **Total** | | **9** | |

The user story text is taken from `USER_REQUIREMENTS.md`; the story points match `SPRINT_PLANNING_EVIDENCE.md` and issue #61.
