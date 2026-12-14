# Sprint 3 – Test Cases

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**User stories:** UR27, UR28, UR29, UR30
**Test execution date:** 14 December 2026

## 1. Test Files

| File | Technique | Tests |
|---|---|---:|
| `test_sprint3.py` | Black-box, specification-based (equivalence partitioning, boundary values) | 31 |
| `test_random_sprint3.py` | Black-box, random-based (seed 2026, 650 generated cases) | 4 |
| `test_white_box_sprint3.py` | White-box (path, condition, data-flow) | 23 |
| `test_concolic_sprint3.py` + `concolic_sprint3.py` | Symbolic execution and concolic testing | 2 |
| `sprint3_test_database.py` | Shared in-memory test database (not a test file) | – |
| **Total** | | **60** |

All test files are in the individual test package `sprint3/kalyan/tests/`.

**Test data** (`sprint3_test_database.py`): project 1 has members 1 and 2; project 2 has member 3. Bug 1 (project 1) is assigned to user 2, bug 2 (project 1) to user 1, bug 3 (project 1) is unassigned and bug 4 (project 2) is assigned to user 3. User 3 is therefore a registered user who is **not** a member of project 1.

## 2. Specification-Based Test Cases

EP = equivalence partitioning, BVA = boundary value analysis. "Actual" is the result of the run on 14 December 2026 (`results/SPRINT3_PYTHON_TEST_RUN.txt`).

### 2.1 UR27 – Clear a Bug Assignment

| ID | Test method | Technique | Input | Expected | Actual |
|---|---|---|---|---|---|
| TC27-01 | `test_TC27_01_assigned_bug_is_cleared` | EP valid | Member 1 clears bug 1 (assigned to user 2) | 200; assignee null; previous assignee 2 | Pass |
| TC27-02 | `test_TC27_02_clearing_unassigned_bug_is_accepted` | BVA (already empty) | Clear bug 3 (no assignee) | 200; previous assignee null | Pass |
| TC27-03 | `test_TC27_03_non_null_assignee_values_are_rejected` | EP invalid | `assignee_id` = 2, 0, "", "null", false, [], {} | 400 each; bug 1 unchanged | Pass |
| TC27-04 | `test_TC27_04_missing_assignee_field_is_rejected` | EP invalid | `{}` | 400 | Pass |
| TC27-05 | `test_TC27_05_non_dictionary_request_is_rejected` | EP invalid | `[None]`, text, number | 400 each | Pass |
| TC27-06 | `test_TC27_06_non_member_cannot_clear` | EP invalid | User 3 (not a member) | 403; bug 1 unchanged | Pass |
| TC27-07 | `test_TC27_07_missing_bug_returns_not_found` | EP invalid | Bug 999 | 404 | Pass |
| TC27-08 | `test_TC27_08_bug_in_other_project_is_not_changed` | EP invalid | Bug 4 through project 1 | 404; bug 4 unchanged | Pass |

### 2.2 UR28 – View Bugs Assigned to Me

| ID | Test method | Technique | Input | Expected | Actual |
|---|---|---|---|---|---|
| TC28-01 | `test_TC28_01_lists_only_my_assigned_bugs` | EP valid | Member 1, project 1 | 200; bug 2 only | Pass |
| TC28-02 | `test_TC28_02_empty_list_when_none_assigned` | BVA (0 bugs) | Member 2 after bug 1 is cleared | 200; empty list | Pass |
| TC28-03 | `test_TC28_03_bugs_in_other_projects_are_not_listed` | EP valid | Member 3, project 2 | 200; bug 4 only | Pass |
| TC28-04 | `test_TC28_04_several_bugs_are_listed_in_id_order` | BVA (many bugs) | Bugs 3, 1, 2 assigned to user 1 | 200; IDs 1, 2, 3 | Pass |
| TC28-05 | `test_TC28_05_response_contains_bug_fields` | EP valid | Member 1 | 10 bug fields returned | Pass |
| TC28-06 | `test_TC28_06_non_member_cannot_view` | EP invalid | User 3, project 1 | 403 | Pass |

### 2.3 UR29 – Add a Comment to a Bug

| ID | Test method | Technique | Input | Expected | Actual |
|---|---|---|---|---|---|
| TC29-01 | `test_TC29_01_member_adds_comment` | EP valid | "I can reproduce this." on bug 1 | 201; comment saved | Pass |
| TC29-02 | `test_TC29_02_surrounding_spaces_are_removed` | EP valid | "  Fixed in build 12.  \n" | 201; text trimmed | Pass |
| TC29-03 | `test_TC29_03_single_character_comment_is_accepted` | BVA (length 1) | "x" | 201 | Pass |
| TC29-04 | `test_TC29_04_empty_or_blank_comment_is_rejected` | BVA (length 0 / blank) | "", " ", tab/new line | 400 each; nothing saved | Pass |
| TC29-05 | `test_TC29_05_non_text_comment_is_rejected` | EP invalid | null, 5, 1.5, true, list, object | 400 each | Pass |
| TC29-06 | `test_TC29_06_missing_comment_field_is_rejected` | EP invalid | `{}` | 400 | Pass |
| TC29-07 | `test_TC29_07_non_dictionary_request_is_rejected` | EP invalid | Text instead of an object | 400 | Pass |
| TC29-08 | `test_TC29_08_non_member_cannot_comment` | EP invalid | User 3 | 403; nothing saved | Pass |
| TC29-09 | `test_TC29_09_missing_bug_returns_not_found` | EP invalid | Bug 999 | 404 | Pass |
| TC29-10 | `test_TC29_10_bug_in_other_project_returns_not_found` | EP invalid | Bug 4 through project 1 | 404; nothing saved | Pass |

### 2.4 UR30 – View Bug Comments

| ID | Test method | Technique | Input | Expected | Actual |
|---|---|---|---|---|---|
| TC30-01 | `test_TC30_01_comments_listed_oldest_first` | EP valid | Two comments by users 1 and 2 | 200; oldest first, with authors | Pass |
| TC30-02 | `test_TC30_02_empty_list_when_no_comments` | BVA (0 comments) | Bug 1, no comments | 200; empty list | Pass |
| TC30-03 | `test_TC30_03_only_this_bugs_comments_are_listed` | EP valid | Comments on bugs 1 and 2; list bug 2 | Only bug 2's comment | Pass |
| TC30-04 | `test_TC30_04_response_contains_comment_fields` | EP valid | One comment | 5 comment fields returned | Pass |
| TC30-05 | `test_TC30_05_non_member_cannot_view` | EP invalid | User 3 | 403 | Pass |
| TC30-06 | `test_TC30_06_missing_bug_returns_not_found` | EP invalid | Bug 999 | 404 | Pass |
| TC30-07 | `test_TC30_07_bug_in_other_project_returns_not_found` | EP invalid | Bug 4 through project 1 | 404 | Pass |

## 3. Random-Based, White-Box and Concolic Test Cases

- Random-based tests: `BLACK_BOX_TESTING.md`, Section 4
- White-box tests (paths CA-P1 to LC-P4): `WHITE_BOX_TESTING.md`
- Symbolic execution path conditions: `SYMBOLIC_EXECUTION.md`
- Concolic runs: `CONCOLIC_TESTING.md` and `results/CONCOLIC_EXPLORATION_RUN.txt`

## 4. How to Run

From the repository root:

```bash
python -m unittest -v sprint3.kalyan.tests.test_sprint3 sprint3.kalyan.tests.test_random_sprint3 sprint3.kalyan.tests.test_white_box_sprint3 sprint3.kalyan.tests.test_concolic_sprint3
```
