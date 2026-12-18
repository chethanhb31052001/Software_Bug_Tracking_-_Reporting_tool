# Sprint 3 – White-Box Testing

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**User stories:** UR27, UR28, UR29, UR30

## 1. Introduction

White-box testing uses the structure of the code to choose tests. The tests are in `test_white_box_sprint3.py` (23 tests). Line numbers below refer to `implementation/assignment_tracking.py` and `implementation/bug_comments.py`.

Techniques used:

- **Path coverage:** one test for every independent path through each function.
- **Branch (decision) coverage:** every `if` is made both true and false.
- **Condition coverage:** both parts of the compound decision on line 29 of `bug_comments.py` are tested separately.
- **Loop coverage:** the list-building loops run zero times and several times.
- **Data-flow / state checks:** error paths must not change the database; the success path changes only the requested record.
- **Parameterised SQL check:** text containing SQL is stored as plain text.

## 2. Control Flow and Cyclomatic Complexity

Each function is a sequence of guard decisions, each of which returns early when true. Cyclomatic complexity V(G) = decisions + 1.

| Function | Decisions (line) | V(G) | Independent paths |
|---|---|---:|---:|
| `clear_bug_assignment` | data not an object (15); `assignee_id` missing (18); `assignee_id` not null (21); not a member (26); bug not found (34) | 6 | 6 |
| `list_assigned_bugs` | not a member (63) | 2 | 2 (+ loop 0 / many) |
| `add_bug_comment` | data not an object (24); text not text **or** blank (29); not a member (34); bug not found (37) | 5 | 5 (+ 2 conditions on line 29) |
| `list_bug_comments` | not a member (65); bug not found (68) | 3 | 3 (+ loop 0 / many) |

## 3. Path Tests

### 3.1 `clear_bug_assignment` (UR27)

| Path | Decisions taken | Test | Expected | Actual |
|---|---|---|---|---|
| CA-P1 | 15 true | `test_CA_P1_line15_true_not_a_dictionary` | 400 | Pass |
| CA-P2 | 15 false, 18 true | `test_CA_P2_line18_true_key_missing` | 400 | Pass |
| CA-P3 | 15, 18 false, 21 true | `test_CA_P3_line21_true_value_not_null` | 400 | Pass |
| CA-P4 | 15, 18, 21 false, 26 true | `test_CA_P4_line26_true_not_a_member` | 403 | Pass |
| CA-P5 | 15, 18, 21, 26 false, 34 true | `test_CA_P5_line34_true_bug_not_found` | 404 | Pass |
| CA-P6 | all false | `test_CA_P6_all_decisions_false_success` | 200 | Pass |
| State | CA-P1 to CA-P5 | `test_CA_error_paths_do_not_change_database` | Database unchanged | Pass |
| State | CA-P6 | `test_CA_success_updates_only_the_requested_bug` | Only bug 1 changed | Pass |

### 3.2 `list_assigned_bugs` (UR28)

| Path | Decisions / loop | Test | Expected | Actual |
|---|---|---|---|---|
| LA-P1 | 63 true | `test_LA_P1_line63_true_not_a_member` | 403 | Pass |
| LA-P2 | 63 false, loop 0 times | `test_LA_P2_member_with_zero_loop_iterations` | 200, empty list | Pass |
| LA-P3 | 63 false, loop 3 times | `test_LA_P3_member_with_several_loop_iterations` | 200, 3 bugs | Pass |

### 3.3 `add_bug_comment` (UR29)

| Path | Decisions taken | Test | Expected | Actual |
|---|---|---|---|---|
| AC-P1 | 24 true | `test_AC_P1_line24_true_not_a_dictionary` | 400 | Pass |
| AC-P2a | 24 false, 29 true by its first condition (not text) | `test_AC_P2a_line29_first_condition_true_not_text` | 400 | Pass |
| AC-P2b | 24 false, 29 true by its second condition (blank text) | `test_AC_P2b_line29_second_condition_true_blank_text` | 400 | Pass |
| AC-P3 | 24, 29 false, 34 true | `test_AC_P3_line34_true_not_a_member` | 403 | Pass |
| AC-P4 | 24, 29, 34 false, 37 true | `test_AC_P4_line37_true_bug_not_found` | 404 | Pass |
| AC-P5 | all false | `test_AC_P5_all_decisions_false_success` | 201 | Pass |
| State | AC-P1 to AC-P4 | `test_AC_error_paths_do_not_insert_comments` | No comment saved | Pass |
| SQL | AC-P5 | `test_AC_sql_text_is_stored_as_plain_text` | `'); DROP TABLE bug_comments; --` saved as text | Pass |

### 3.4 `list_bug_comments` (UR30)

| Path | Decisions / loop | Test | Expected | Actual |
|---|---|---|---|---|
| LC-P1 | 65 true | `test_LC_P1_line65_true_not_a_member` | 403 | Pass |
| LC-P2 | 65 false, 68 true | `test_LC_P2_line68_true_bug_not_found` | 404 | Pass |
| LC-P3 | 65, 68 false, loop 0 times | `test_LC_P3_zero_loop_iterations` | 200, empty list | Pass |
| LC-P4 | 65, 68 false, loop 3 times | `test_LC_P4_several_loop_iterations` | 200, 3 comments in order | Pass |

## 4. Results

| Measure | Result |
|---|---|
| White-box tests | 23 run, 23 passed, 0 failed |
| Independent paths covered | 16 of 16 (6 + 2 + 5 + 3), plus both conditions on line 29 and 0 / many loop iterations |
| Statement coverage (white-box tests alone) | 45/45 (100%) |
| Branch coverage (white-box tests alone) | 24/24 (100%) |

Recorded output: `results/SPRINT3_PYTHON_TEST_RUN.txt` and `results/COVERAGE_BY_TECHNIQUE.txt`.
