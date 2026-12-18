# Sprint 3 – Integration and Regression Testing (Kalyan's Contribution)

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-14 Complete Integration and Regression Testing (#64) – group issue
**Test run date:** 14 December 2026 (repository `main` at commit `3db80da`)
**Recorded output:** `INTEGRATION_REGRESSION_RUN.txt` (this folder)

## 1. Scope

This document records my contribution to #64:

1. **Integration of my Sprint 3 user stories (UR27–UR30)** with my Sprint 1 and Sprint 2 modules, and with the shared Flask application.
2. **Regression testing** of every test suite currently in the repository, to check that existing functionality still works.
3. **Defects** found, with evidence and the recommended fix.

On 14 December 2026, Sprint 3 code from Chethan and Shashank was not yet in the repository, so it is not covered here. The same run can be repeated once it is merged (Section 6).

## 2. Integration Tests

### 2.1 My Sprint 1–3 modules working together

File: `test_integration_sprint1_to_3.py` (7 tests). Each test runs a workflow on one database, passing results from one sprint's module to the next.

| ID | Scenario | Modules used | Result |
|---|---|---|---|
| IT-01 | Full lifecycle: submit with severity → duplicate rejected → assign → appears in "assigned to me" → comment → status change → clear assignment → reassign → details, history and comments all correct | All 11 functions from Sprints 1–3 | Pass |
| IT-02 | Editing a bug keeps its comments and assignment | `edit_bug`, `assign_bug`, `add_bug_comment`, `list_assigned_bugs`, `list_bug_comments` | Pass |
| IT-03 | A resolved title can be reused, and the new bug's comments are separate from the old bug's | `create_bug_without_duplicates`, `update_bug_status`, comments | Pass |
| IT-04 | "Assigned to me" matches the bugs assigned to that user in the project bug list | `list_project_bugs`, `assign_bug`, `list_assigned_bugs` | Pass |
| IT-05 | A bug from another project cannot be viewed, assigned, cleared or commented on | `get_bug`, `assign_bug`, `clear_bug_assignment`, comments | Pass |
| IT-06 | A non-member is refused (403) by all 10 actions | All modules | Pass |
| IT-07 | An empty request does not clear an assignment | `assign_bug`, `clear_bug_assignment`, `get_bug` | Pass |

### 2.2 UR27–UR30 through the shared Flask application

File: `test_shared_app_ur27_ur30.py` (13 tests). These send HTTP requests to the shared routes with the Flask test client. `main.py` is now in `src/bug_tracker/` and is found automatically (another folder can be given in `BUG_TRACKER_APP_DIR`). On 14 December, before `main.py` was committed, the folder had to be passed in `BUG_TRACKER_APP_DIR`.

| ID | Route and scenario | Result |
|---|---|---|
| SA27-01 | `PATCH …/assignee` with `null` clears the assignment | Pass |
| SA27-02 | Clearing a missing bug returns 404 | Pass |
| SA27-03 | A non-member cannot clear (403) | Pass |
| SA27-04 | An empty request `{}` must not clear the assignment | Pass after the INT-01 fix (was an expected failure before) |
| SA28-01 | `GET …/assigned-to-me` lists the caller's bugs | Pass |
| SA28-02 | The list is empty after the assignment is cleared | Pass |
| SA28-03 | A non-member cannot view the list (403) | Pass |
| SA29-01 | `POST …/comments` saves the comment with spaces trimmed | Pass |
| SA29-02 | A blank comment is rejected (400) | Pass |
| SA29-03 | A non-member cannot comment (403) | Pass |
| SA30-01 | `GET …/comments` lists comments oldest first | Pass |
| SA30-02 | Comments for a missing bug return 404 | Pass |
| SA30-03 | A non-member cannot view comments (403) | Pass |

SA27-04 was first marked `@unittest.expectedFailure`, so the suite reported the known defect instead of hiding it. After INT-01 was fixed (Section 7), the marker was removed and all 13 tests pass.

## 3. Regression Tests

Every suite in the repository was run again on 14 December, before the defect fixes. Commands and output are in `INTEGRATION_REGRESSION_RUN.txt`. The re-run after the fixes is in Section 7.

| Suite | Tests | Passed | Errors | Result |
|---|---:|---:|---:|---|
| Chethan – Sprint 1 and 2 | 28 | 28 | 0 | Pass |
| Shashank – Sprint 1 and 2 | 24 | 24 | 0 | Pass |
| Vaishnavi – Sprint 1 and 2 | 40 | 40 | 0 | Pass |
| Vaishnavi – Sprint 3 `test_sprint3` | 20 | 20 | 0 | Pass (run on its own) |
| Vaishnavi – Sprint 3 `test_random_sprint3` | 7 | 7 | 0 | Pass (run on its own) |
| Vaishnavi – Sprint 3 `test_additional_sprint3` | 3 | 0 | 3 | **Error – finding INT-02** |
| Kalyan – Sprint 1 and 2 | 53 | 53 | 0 | Pass |
| Kalyan – Sprint 3 | 60 | 60 | 0 | Pass |
| Shared `test_main.py` + Sprint 2 team acceptance tests | 109 | 109 | 0 | Pass |
| Repository `tests/` folder | 0 | – | – | No tests yet |
| **Total** | **344** | **341** | **3** | |

**Conclusion:** no regressions in existing functionality. 341 of the 344 tests pass; the 3 errors come from a file path in one test file (INT-02), not from a change in the application's behaviour.

## 4. Defects and Findings

| ID | Where | Finding | Evidence | Severity | Recommended action | Status |
|---|---|---|---|---|---|---|
| **INT-01** | Shared `main.py`, `assign_bug` route | An empty request `{}` to `PATCH …/assignee` clears the assignee and returns 200, because a missing `assignee_id` is read as `null`. UR27 requires the assignee to be set to `null` explicitly, so a malformed request can silently remove an assignment. My UR27 module returns 400 (IT-07). | SA27-04 | Medium (unintended data change) | In `assign_bug`, return 400 when `"assignee_id"` is not in the request, before reading it | **Fixed** (Section 7) |
| **INT-02** | `sprint3/vaishnavi/tests/test_additional_sprint3.py`, line 9 | The path to the implementation is built as `Path(__file__).parent / "implementation"` (i.e. `tests/implementation`), which does not exist, so all 3 tests error. With `Path(__file__).parent.parent / "implementation"` all 3 pass (checked in a scratch copy only; the file in the repository was not changed). | Run log | Low (test file only) | Change line 9 to `.parent.parent` | **Fixed** (Section 7) |
| **INT-03** | `sprint3/vaishnavi/tests/test_sprint3.py` and `test_random_sprint3.py` | Each file passes on its own, but run together in one process the second `setUpClass` fails with `UNIQUE constraint failed: auth_tokens.token_hash`: both create the token `valid-token` in the same module-level in-memory database. | Run log | Low (test isolation) | Use a different token in each file, or reset the database in `setUpClass` | **Fixed** (Section 7) |
| T-01 | Repository | `main.py` and `test_main.py` are still not committed; `src/bug_tracker/main.py` is an empty file. | `git ls-files` | High for the submission | Commit the shared application and its tests | **Fixed** (Section 7) |
| T-02 | Shared `main.py`, `create_bug` | DEF-01 is still present: `"environment": null` returns HTTP 500. | Re-checked 14 December 2026 | Medium | Check the type of optional fields | **Fixed** (Section 7) |
| T-03 | `sprint2/shashank/implementation/bug_reporting.py`, line 15 | Priority values still differ from the shared app (`low/medium/high/critical` against `low/normal/high/urgent`). | Re-checked 14 December 2026 | Low | Agree one list | Open (from #37) |

No defects were found in my Sprint 1–3 modules: all my unit, integration and regression tests pass.

## 5. Critical Issues

On 14 December the issue that affected the final submission directly was **T-01**: without `main.py` in the repository, the shared application and its tests could not be run from the submitted code. T-01, INT-01, INT-02, INT-03 and T-02 have since been fixed (Section 7). T-03 (Shashank's priority values) is still open and does not stop any test from passing.

## 6. How to Run

From the repository root:

```bash
# Integration: my Sprint 1-3 modules
python -m unittest -v sprint3.kalyan.integration.test_integration_sprint1_to_3

# Integration: UR27-UR30 through the shared app (src/bug_tracker/main.py)
python -m unittest -v sprint3.kalyan.integration.test_shared_app_ur27_ur30

# Shared application tests, including the defect regression tests
python -m unittest discover -s tests -t .
```

The regression commands for every suite are listed in `INTEGRATION_REGRESSION_RUN.txt`.

## 7. Defect Fixes and Re-run (14 December 2026)

| ID | Fix | File(s) | Checked by |
|---|---|---|---|
| T-01 | Shared application committed as `src/bug_tracker/main.py`; its tests as `tests/test_main.py`. `tests/__init__.py` adds `src/bug_tracker` to the import path | `src/bug_tracker/main.py`, `tests/` | `python -m unittest discover -s tests -t .` |
| INT-01 | `assign_bug` returns 400 when `assignee_id` is missing; `{"assignee_id": null}` still clears the assignment | `src/bug_tracker/main.py` | `tests/test_defect_fixes.py` (4 tests), SA27-04 |
| T-02 / DEF-01 | `create_bug` returns 400 when an optional field is not text, and stores the fields trimmed, as the edit route already did | `src/bug_tracker/main.py` | `tests/test_defect_fixes.py` (3 tests) |
| INT-02 | Implementation path changed to `Path(__file__).parent.parent / "implementation"` | `sprint3/vaishnavi/tests/test_additional_sprint3.py` | 3 tests now pass |
| INT-03 | Each test class reloads the UR36 and UR39 modules in `setUpClass`, so it starts with fresh in-memory databases | `sprint3/vaishnavi/tests/test_sprint3.py`, `test_random_sprint3.py` | Both files pass together, in either order |

The 7 tests in `tests/test_defect_fixes.py` fail against the earlier `main.py` and pass against the fixed one. The Sprint 2 team acceptance suite now finds `main.py` itself and is run from the repository root.

**Re-run after the fixes** (`DEFECT_FIX_REGRESSION_RUN.txt`):

| Suite | Tests | Passed |
|---|---:|---:|
| Shared app – `tests/` (`test_main.py` 49 + `test_defect_fixes.py` 7) | 56 | 56 |
| Sprint 2 team acceptance tests | 60 | 60 |
| Kalyan – shared-app integration UR27–UR30 | 13 | 13 |
| Kalyan – integration across Sprints 1–3 | 7 | 7 |
| Chethan – Sprint 1 and 2 | 28 | 28 |
| Shashank – Sprint 1 and 2 | 24 | 24 |
| Vaishnavi – Sprint 1 and 2 | 40 | 40 |
| Kalyan – Sprint 1 and 2 | 53 | 53 |
| Kalyan – Sprint 3 | 60 | 60 |
| Vaishnavi – Sprint 3 (all three files together) | 30 | 30 |
| **Total** | **371** | **371** |

## 8. Final Re-run after Chethan's Sprint 3 Merge (15 December 2026)

After the fixes were merged (PR #81), Chethan's Sprint 3 work (UR13, UR32, UR37) was merged in PR #82. Every suite was run again on `main` at `bb3add1` (`FINAL_REGRESSION_RUN.txt`).

| Suite | Tests | Passed |
|---|---:|---:|
| All suites in Section 7 | 371 | 371 |
| Chethan – Sprint 3 (specification-based, random, white-box) | 45 | 45 |
| **Total** | **416** | **416** |

Chethan's three concolic explorers also ran without errors. No new defects were found. Shashank's Sprint 3 work is not yet in the repository.

