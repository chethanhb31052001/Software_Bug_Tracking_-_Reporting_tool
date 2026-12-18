# Sprint 3 Individual Implementation - Kalyan

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Assigned User Stories:** UR27, UR28, UR29 and UR30
**Related issue:** S3-11 Implement Assigned User Stories (#61)

## 1. Introduction

This document presents the individual implementation work for the four user stories assigned during Sprint 3:

- UR27 – Clear a Bug Assignment
- UR28 – View Bugs Assigned to Me
- UR29 – Add a Comment to a Bug
- UR30 – View Bug Comments

The implementation follows the same structure as my Sprint 1 and Sprint 2 work. Each module takes a database connection and returns a response dictionary together with an HTTP-style status code. Project membership is checked with the Sprint 1 function `is_project_member()` from `sprint1/kalyan/implementation/bug_reporting.py`, so the rule is defined in one place.

The corresponding routes in the shared Flask application (`assign_bug` with a null assignee, `list_my_assigned_bugs`, `add_bug_comment`, `list_bug_comments`) were inspected to keep the behaviour consistent.

## 2. Implementation Structure

```text
sprint3/kalyan/implementation/
│
├── __init__.py
├── assignment_tracking.py
├── bug_comments.py
│
├── UR27_CLEAR_BUG_ASSIGNMENT.md
├── UR28_VIEW_ASSIGNED_BUGS.md
├── UR29_ADD_BUG_COMMENT.md
├── UR30_VIEW_BUG_COMMENTS.md
│
└── SPRINT3_IMPLEMENTATION.md
```

### 2.1 Module Responsibilities

| Python module | User story | Function | Responsibility |
|---|---|---|---|
| assignment_tracking.py | UR27 | `clear_bug_assignment()` | Clearing a bug's assignee |
| assignment_tracking.py | UR28 | `list_assigned_bugs()` | Listing the bugs assigned to the user |
| bug_comments.py | UR29 | `add_bug_comment()` | Adding a comment to a bug |
| bug_comments.py | UR30 | `list_bug_comments()` | Listing a bug's comments |

## 3. Validation and Error Handling

| Check | UR27 | UR28 | UR29 | UR30 | Response |
|---|:---:|:---:|:---:|:---:|---|
| Request data is a JSON object | ✓ | – | ✓ | – | 400 |
| Required field present and valid (`assignee_id` is null / `comment_text` is non-blank text) | ✓ | – | ✓ | – | 400 |
| Requesting user is a project member | ✓ | ✓ | ✓ | ✓ | 403 |
| Bug exists in the same project | ✓ | – | ✓ | ✓ | 404 |
| Success | 200 | 200 | 201 | 200 | |

All database queries use parameters (`?`), not string building, so input cannot change the SQL. Every query that reads or updates a bug also filters by `project_id`, so records from another project are never returned or changed.

## 4. Sprint 3 Allocation

| Requirement | User story | Story points |
|---|---|---:|
| UR27 | Clear a bug assignment | 2 |
| UR28 | View bugs assigned to me | 2 |
| UR29 | Add a comment to a bug | 3 |
| UR30 | View bug comments | 2 |
| **Total** | **4 user stories** | **9** |

## 5. Related Evidence

- User stories: `sprint3/kalyan/user_stories/SPRINT3_USER_STORIES.md`
- Story documents: `UR27_CLEAR_BUG_ASSIGNMENT.md`, `UR28_VIEW_ASSIGNED_BUGS.md`, `UR29_ADD_BUG_COMMENT.md`, `UR30_VIEW_BUG_COMMENTS.md`
- Testing: issue S3-12 (#62), recorded in `sprint3/kalyan/tests/` and `sprint3/kalyan/results/`
