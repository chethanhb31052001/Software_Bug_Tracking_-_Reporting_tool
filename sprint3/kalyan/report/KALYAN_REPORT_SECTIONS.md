# Group Report – Kalyan's Sections (for consolidation)

**Related issue:** S3-16 Consolidate and Finalise Group Report (#66) – group issue
**Contributor:** Kalyan
**Purpose:** report-ready text for my part of the group report: my implementation, testing, EVM and COCOMO II work. Every figure below is taken from files on `main` (listed under each section and in Appendix A), so the consolidated report stays consistent with the repository.
**Length:** about 980 words of report text (Sections 1–6), leaving room within the group's 5,000-word limit. Tables can be moved to the appendices if the word count needs reducing.

---

## 1. Individual Contribution Summary

I was allocated 13 user stories worth 33 story points, agreed in Planning Poker (`docs/cmmi_level_2/03_project_planning/planning_evidence.md`). All 13 were implemented, tested and merged in their planned sprint.

| Sprint | User stories | Points | Tests | Result |
|---|---|---:|---:|---|
| 1 | UR14 Submit bug report, UR18 Set severity, UR20 View project bugs, UR21 View bug report, UR22 Edit bug report | 12 | 30 | All pass |
| 2 | UR23 Prevent duplicate open bugs, UR24 Change status, UR25 Record status history, UR26 Assign bug | 12 | 23 | All pass |
| 3 | UR27 Clear assignment, UR28 View my assigned bugs, UR29 Add comment, UR30 View comments | 9 | 60 | All pass |
| **Total** | **13 stories** | **33** | **113** + 7 integration | **100% statement and branch coverage** |

Evidence folders: `sprint1/kalyan/`, `sprint2/kalyan/`, `sprint3/kalyan/`.

## 2. Implementation

Each user story is a Python function that takes an SQLite connection, the project, bug and user identifiers and the request data, and returns a response body with an HTTP status code. This keeps the business rules separate from Flask, so they can be unit-tested directly against an in-memory database.

All functions follow the same order of checks: request format (400), project membership (403), bug exists in the project (404), then the database change. Membership is checked by `is_project_member()`, written in Sprint 1 and reused by every later story. All SQL uses parameterised queries.

- **Sprint 1** covered submitting, viewing and editing bug reports, with validation of required text fields and of the allowed severity values.
- **Sprint 2** added duplicate detection for open bugs, status changes with a recorded status history, and assignment to project members only.
- **Sprint 3** added clearing an assignment (it must be explicitly requested with `assignee_id: null`), a list of the bugs assigned to the current user, and comments that are stored trimmed and listed in order.

My modules total 471 SLOC (198, 151 and 122 per sprint; `sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt`).

## 3. Testing

| Technique | Where used | Tests | Coverage of the code tested |
|---|---|---:|---|
| Specification-based (positive and negative tests from acceptance criteria) | Sprints 1–2 | 53 | 139/139 statements, 72/72 branches |
| Equivalence partitioning and boundary value analysis | Sprint 3 | 31 | 100% statement and branch |
| Random-based (seed 2026, 650 cases, independent oracle) | Sprint 3 | 4 | 93.3% statements, 87.5% branches |
| White-box (path, condition, loop and state testing) | Sprint 3 | 23 | 100% statement and branch |
| Symbolic execution and concolic testing (16 paths) | Sprint 3 | 2 | 100% statement and branch |
| Integration across my Sprint 1–3 modules | Sprint 3 | 7 | 85.9% statements on its own |
| Integration through the shared Flask application | Sprint 3 | 13 | All pass (after the INT-01 fix) |

**Combined result:** 120 of 120 tests pass in my test packages. Coverage of all my implementation modules is 184/184 statements and 96/96 branches (100%), measured with Coverage.py in branch mode (`sprint3/kalyan/final_evidence/`).

In Sprints 1 and 2, coverage measurement found five uncovered lines at 95%. One test was added for each, which raised coverage to 100%. In Sprint 3, random testing missed three rare error branches, which shows why specification-based and white-box tests were also needed. For the concolic testing I built a small explorer: it runs each function, records the branches taken, negates them to generate new inputs, and found all 16 feasible paths. Two faults in the explorer itself were found and fixed (`sprint3/kalyan/tests/CONCOLIC_TESTING.md`).

**Defects found:** DEF-01 (non-text optional fields cause HTTP 500 in the shared `create_bug()` route; handled in my module), INT-01 (an empty request clears an assignee in the shared `main.py`), and INT-02/INT-03 (path and shared-database problems in another member's Sprint 3 test files). All four have been fixed: INT-01 and DEF-01 in the shared `main.py`, with 7 regression tests in `tests/test_defect_fixes.py`, and INT-02/INT-03 in the test files. After the fixes, all 371 tests in the repository pass.

## 4. Earned Value Management

Budget: 33 points × 3 hours = 99 hours (BAC). No timesheets were kept, so actual cost (AC) is a retrospective estimate. Sprint 3 hours were scaled to each story's measured size, decisions and tests (`sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md`).

| Sprint | PV (h) | EV (h) | AC (h) | SV | CV | SPI | CPI |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 36 | 36 | 34 | 0 | +2 | 1.00 | 1.06 |
| 2 | 36 | 36 | 32 | 0 | +4 | 1.00 | 1.13 |
| 3 | 27 | 27 | 28 | 0 | −1 | 1.00 | 0.96 |
| **Total** | **99** | **99** | **94** | **0** | **+5** | **1.00** | **1.05** |

All work was delivered on schedule (SPI 1.00) and about 5% under budget (CPI 1.05). Sprint 2 was the most efficient because it reused Sprint 1 code. Sprint 3 was slightly over budget because it required three additional testing techniques. Because AC is estimated, CPI should be treated as indicative.

## 5. COCOMO II Estimate

I applied the COCOMO II Post-Architecture model (A = 2.94, B = 0.91, C = 3.67, D = 0.28) to the final measured size of the whole product. That size is 3.083 KSLOC: the shared `main.py` (1,407 SLOC) plus all members' individual modules (1,676 SLOC). All scale factors and effort multipliers were rated Nominal (ΣSF = 18.97, ΠEM = 1.00), because the team, process and architecture did not change.

| Measure | Sprint 2 estimate (1.392 KSLOC) | Final estimate (3.083 KSLOC) |
|---|---:|---:|
| Exponent E | 1.0997 | 1.0997 |
| Effort | 4.23 PM (643 h) | **10.14 PM (≈1,541 h)** |
| Schedule | 5.80 months | **7.67 months** |
| Average staffing | 0.73 | **1.32** |

For my own 0.471 KSLOC, the model gives 1.28 PM (≈195 h), about twice my estimated 94 hours. This is expected: COCOMO II is calibrated on commercial projects, which include requirements, design, deployment and management effort that is much smaller here. The ratings were also not calibrated for this team (`sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md`).

## 6. Team Work I Contributed

- Sprint 2 team testing: I ran every member's test suites, recorded the commands needed to run them, and wrote a team acceptance suite that tests all 27 Sprint 1–2 requirements against the shared application (`sprint2/kalyan/team_testing/`).
- Team EVM for Sprints 1–2 from the members' reported hours (`sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`).
- Sprint 3 integration and regression testing across all members' suites (`sprint3/kalyan/integration/`): 344 tests run and 341 passed at first; after I committed the shared application and fixed the four defects found, 371 run and 371 pass; after Chethan's Sprint 3 work was merged, 416 run and 416 pass.

---

## Appendix A – Evidence Index for My Sections

| Report section | Repository evidence |
|---|---|
| 1 Contribution | `sprint{1,2,3}/kalyan/user_stories/`, `docs/cmmi_level_2/03_project_planning/planning_evidence.md` |
| 2 Implementation | `sprint{1,2,3}/kalyan/implementation/` |
| 3 Testing | `sprint{1,2,3}/kalyan/tests/`, `sprint{1,2,3}/kalyan/results/`, `sprint2/kalyan/coverage/`, `sprint3/kalyan/integration/`, `sprint3/kalyan/final_evidence/` |
| 4 EVM | `sprint2/kalyan/evm/`, `sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md` |
| 5 COCOMO II | `sprint2/kalyan/cocomo/`, `sprint3/kalyan/cocomo/` |
| 6 Team work | `sprint2/kalyan/team_testing/`, `sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`, `sprint3/kalyan/integration/` |

## Appendix B – References for My Sections (Harvard style)

- Boehm, B.W., Abts, C., Brown, A.W., Chulani, S., Clark, B.K., Horowitz, E., Madachy, R., Reifer, D.J. and Steece, B. (2000) *Software Cost Estimation with COCOMO II*. Upper Saddle River, NJ: Prentice Hall.
- Godefroid, P., Klarlund, N. and Sen, K. (2005) 'DART: Directed Automated Random Testing', *Proceedings of the ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*, pp. 213–223.
- King, J.C. (1976) 'Symbolic execution and program testing', *Communications of the ACM*, 19(7), pp. 385–394.
- Myers, G.J., Sandler, C. and Badgett, T. (2011) *The Art of Software Testing*. 3rd edn. Hoboken, NJ: Wiley.
- Project Management Institute (2019) *The Standard for Earned Value Management*. Newtown Square, PA: PMI.
