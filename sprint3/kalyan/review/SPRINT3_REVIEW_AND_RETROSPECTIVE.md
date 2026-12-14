# Sprint 3 Review and Retrospective – Kalyan's Input

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Related issue:** S3-18 Conduct Sprint 3 Review and Retrospective (#68) – group issue
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Recorded:** 14 December 2026, from the GitHub issues, pull requests and evidence on `main`
**Purpose:** my part of the Sprint 3 review (what I completed, planned against completed) and my retrospective findings, for the team's review.

## 1. Sprint Review – My Sprint 3 User Stories

| Story | Description | Points | Status | Tests | Evidence |
|---|---|---:|---|---:|---|
| UR27 | Clear a bug assignment | 2 | Done | 17 | PR #73, PR #74 |
| UR28 | View bugs assigned to me | 2 | Done | 10 | PR #73, PR #74 |
| UR29 | Add a comment to a bug | 3 | Done | 19 | PR #73, PR #74 |
| UR30 | View bug comments | 2 | Done | 12 | PR #73, PR #74 |
| **Total** | | **9** | **4 of 4 done** | **58 + 2 concolic = 60** | |

All 60 Sprint 3 tests pass, with 45/45 statements and 24/24 branches covered (`sprint3/kalyan/results/`).

## 2. Sprint Review – My Sprint 3 Tasks

| Issue | Task | Type | My status | Evidence |
|---|---|---|---|---|
| #61 | Implement assigned user stories | Individual | Done – issue closed | PR #73 |
| #62 | Test assigned user stories | Individual | Done – issue closed | PR #74 |
| #63 | Update EVM and COCOMO II for the final scope | Individual | Done – issue closed | PR #75 |
| #64 | Integration and regression testing | Group | My part done; issue open for the team | PR #76 |
| #65 | Final test coverage and testing evidence | Group | My part done; issue open for the team | PR #77 |
| #66 | Consolidate and finalise the group report | Group | My sections done; issue open for the team | PR #78 |
| #67 | Final README and submission ZIP | Group | My README and ZIP check done; issue open for the team | PR #79 |
| #68 | Sprint 3 review and retrospective | Group | This document; issue open for the team | This PR |

**Incomplete work (team level, outside my own tasks):**
- The group report still has to be consolidated (#66).
- The final ZIP has to be built and submitted (#67).
- The real `main.py` and `test_main.py` have to be committed: `src/bug_tracker/main.py` and the files in `tests/` are still empty.
- The defects reported in #64 have to be fixed by their owners: INT-01 and DEF-01 in the shared `main.py`, and INT-02 and INT-03 in another member's Sprint 3 test files.

## 3. Planned versus Completed

| Sprint | Planned points | Completed points | Planned stories | Completed stories | Tests passing |
|---|---:|---:|---:|---:|---:|
| 1 | 12 | 12 | 5 | 5 | 30 / 30 |
| 2 | 12 | 12 | 4 | 4 | 23 / 23 |
| 3 | 9 | 9 | 4 | 4 | 60 / 60 |
| **Total** | **33** | **33** | **13** | **13** | **113 / 113** (+7 integration) |

Final EVM (`sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md`): BAC 99 h, EV 99 h, AC 94 h (estimated), SPI 1.00, CPI 1.05. Sprint 3 CPI was 0.96, slightly over budget.

## 4. Retrospective

### 4.1 What went well

1. **Reuse of earlier work.** `is_project_member()` and the response pattern `(dict, status code)` from Sprint 1 were reused in every later story, so Sprints 2 and 3 needed less new code. Sprint 2 had the best cost performance (CPI 1.13).
2. **Testing beyond line coverage.** Measuring coverage found five untested lines in Sprints 1–2. In Sprint 3, random testing missed three rare error branches, and these were reached by the specification-based and white-box tests. Using several techniques together gave 100% statement and branch coverage across all my modules (184/184 statements, 96/96 branches).
3. **Integration testing found real defects.** Testing my functions through the shared Flask app found INT-01 (an empty request clears an assignee). The regression run found INT-02 and INT-03 in another member's test files.
4. **Traceable evidence.** Each task has its own branch, pull request and evidence folder, and every figure in the report can be traced to a file on `main`.

### 4.2 What did not go well

1. **No timesheets.** Actual hours were estimated after the work was done, so CPI is only indicative.
2. **Evidence committed late.** My Sprint 1 implementation and test evidence was merged on 9 December (PR #44, #45), after Sprint 1 ended on 23 November.
3. **The shared `main.py` is not in the repository.** Shared-app tests need a local copy, the final ZIP cannot run the shared app yet, and the COCOMO II size of `main.py` was measured from a copy outside the repository.
4. **Defects in the shared app were not fixed in the shared code.** DEF-01 was found in Sprint 1 and is still present in the shared `main.py`. My module handles it, but the shared route does not.
5. **Faults in my own test tool.** The concolic explorer had two faults: it misread multi-line `return` statements, and it switched off coverage measurement. Both were found and fixed, but they cost time and are why Sprint 3 went slightly over budget.

### 4.3 Lessons learned and improvements

| Finding | Improvement for future projects |
|---|---|
| Estimated actual hours | Record time per task when it is done (for example, a time field on each GitHub issue) |
| Late evidence | Merge implementation and test evidence in the same sprint as the work, through a pull request per story |
| Shared code outside the repository | Commit the shared application at the start, so that everyone tests the same version |
| Defects found but not fixed | Raise each defect as its own GitHub issue with an owner and a sprint, not only in evidence files |
| Test tools need testing too | Check new test tools against a known small example before using their results |
| Random testing alone missed error branches | Keep combining specification-based, white-box and random testing |

## 5. Final Sprint Outcome (my part)

All 9 of my Sprint 3 story points are complete, tested and merged, as are all 33 points of my work across the three sprints. My three individual Sprint 3 issues (#61–#63) are closed. My contributions to the five group issues (#64–#68) are committed, and those issues stay open for the team to complete the shared work listed in Section 2.
