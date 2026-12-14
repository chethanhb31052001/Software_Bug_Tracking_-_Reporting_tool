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

File: `test_shared_app_ur27_ur30.py` (13 tests). These send HTTP requests to the shared routes with the Flask test client. Because `main.py` is not in the repository (T-01), the folder holding it is passed in `BUG_TRACKER_APP_DIR`; without it, all 13 tests are skipped with that reason.

| ID | Route and scenario | Result |
|---|---|---|
| SA27-01 | `PATCH …/assignee` with `null` clears the assignment | Pass |
| SA27-02 | Clearing a missing bug returns 404 | Pass |
| SA27-03 | A non-member cannot clear (403) | Pass |
| SA27-04 | An empty request `{}` must not clear the assignment | **Expected failure – defect INT-01** |
| SA28-01 | `GET …/assigned-to-me` lists the caller's bugs | Pass |
| SA28-02 | The list is empty after the assignment is cleared | Pass |
| SA28-03 | A non-member cannot view the list (403) | Pass |
| SA29-01 | `POST …/comments` saves the comment with spaces trimmed | Pass |
| SA29-02 | A blank comment is rejected (400) | Pass |
| SA29-03 | A non-member cannot comment (403) | Pass |
| SA30-01 | `GET …/comments` lists comments oldest first | Pass |
| SA30-02 | Comments for a missing bug return 404 | Pass |
| SA30-03 | A non-member cannot view comments (403) | Pass |

SA27-04 is marked `@unittest.expectedFailure`, so the suite reports the known defect instead of hiding it. When INT-01 is fixed, Python reports it as an "unexpected success", which shows that the marker can then be removed.

## 3. Regression Tests

Every suite in the repository was run again. Commands and output are in `INTEGRATION_REGRESSION_RUN.txt`.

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
| **INT-01** | Shared `main.py`, `assign_bug` route | An empty request `{}` to `PATCH …/assignee` clears the assignee and returns 200, because a missing `assignee_id` is read as `null`. UR27 requires the assignee to be set to `null` explicitly, so a malformed request can silently remove an assignment. My UR27 module returns 400 (IT-07). | SA27-04 | Medium (unintended data change) | In `assign_bug`, return 400 when `"assignee_id"` is not in the request, before reading it | **Open – reported to the team** |
| **INT-02** | `sprint3/vaishnavi/tests/test_additional_sprint3.py`, line 9 | The path to the implementation is built as `Path(__file__).parent / "implementation"` (i.e. `tests/implementation`), which does not exist, so all 3 tests error. With `Path(__file__).parent.parent / "implementation"` all 3 pass (checked in a scratch copy only; the file in the repository was not changed). | Run log | Low (test file only) | Change line 9 to `.parent.parent` | **Open – reported to Vaishnavi** |
| **INT-03** | `sprint3/vaishnavi/tests/test_sprint3.py` and `test_random_sprint3.py` | Each file passes on its own, but run together in one process the second `setUpClass` fails with `UNIQUE constraint failed: auth_tokens.token_hash`: both create the token `valid-token` in the same module-level in-memory database. | Run log | Low (test isolation) | Use a different token in each file, or reset the database in `setUpClass` | **Open – reported to Vaishnavi** |
| T-01 | Repository | `main.py` and `test_main.py` are still not committed; `src/bug_tracker/main.py` is an empty file. | `git ls-files` | High for the submission | Commit the shared application and its tests | Open (from #37) |
| T-02 | Shared `main.py`, `create_bug` | DEF-01 is still present: `"environment": null` returns HTTP 500. | Re-checked 14 December 2026 | Medium | Check the type of optional fields | Open (from #37) |
| T-03 | `sprint2/shashank/implementation/bug_reporting.py`, line 15 | Priority values still differ from the shared app (`low/medium/high/critical` against `low/normal/high/urgent`). | Re-checked 14 December 2026 | Low | Agree one list | Open (from #37) |

No defects were found in my Sprint 1–3 modules: all my unit, integration and regression tests pass.

## 5. Critical Issues

The only issue that affects the final submission directly is **T-01**: without `main.py` in the repository, the shared application and its tests cannot be run from the submitted code. INT-01 and T-02 are behaviour defects in the shared application and should be fixed before the final run. INT-02 and INT-03 affect test execution only.

## 6. How to Run

From the repository root:

```bash
# Integration: my Sprint 1-3 modules
python -m unittest -v sprint3.kalyan.integration.test_integration_sprint1_to_3

# Integration: UR27-UR30 through the shared app (folder holding main.py)
BUG_TRACKER_APP_DIR=path/to/folder python -m unittest -v sprint3.kalyan.integration.test_shared_app_ur27_ur30
```

The regression commands for every suite are listed in `INTEGRATION_REGRESSION_RUN.txt`.
