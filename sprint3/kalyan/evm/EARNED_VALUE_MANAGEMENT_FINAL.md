# Earned Value Management (EVM) – Final, Sprints 1 to 3 (Kalyan)

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-13 Update EVM and COCOMO II Estimation for Final Project Scope (#63)
**Reporting date:** 14 December 2026
**Previous version:** `sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md` (Sprints 1 and 2)

## 1. Purpose

This document updates my individual Earned Value Management to the complete scope of my assigned work: all 13 user stories across Sprints 1, 2 and 3, including the Sprint 3 results.

## 2. Value Unit, Budget and Data

- **Value unit:** story points from `SPRINT_PLANNING_EVIDENCE.md` and `USER_REQUIREMENTS.md`.
- **Budget rate:** 3 person-hours per story point, the team rate used in `sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`.
- **Budget at Completion (BAC):** 33 points × 3 = **99 hours**. The 33 points match my total in `docs/cmmi_level_2/03_project_planning/planning_evidence.md`.
- **Earned:** a story is earned when its implementation and passing tests are merged to `main`.
- **Actual Cost (AC):** my estimated hours. No timesheet was kept, so all AC values are retrospective estimates (Section 4).

| Sprint | Stories | Points | Planned hours (PV) | Evidence on `main` |
|---|---|---:|---:|---|
| 1 | UR14, UR18, UR20, UR21, UR22 | 12 | 36 | `sprint1/kalyan/` (PR #44); 30 tests pass |
| 2 | UR23, UR24, UR25, UR26 | 12 | 36 | `sprint2/kalyan/` (PR #44, #45); 23 tests pass |
| 3 | UR27, UR28, UR29, UR30 | 9 | 27 | `sprint3/kalyan/` (PR #73 implementation, PR #74 testing); 60 tests pass |
| **Total** | **13 stories** | **33** | **99** | |

## 3. Formulas

- SV = EV − PV (schedule variance)
- CV = EV − AC (cost variance)
- SPI = EV / PV (schedule performance index)
- CPI = EV / AC (cost performance index)

## 4. Sprint 3 Actual Hours

Sprint 1 and 2 hours (34 and 32) are taken unchanged from my Sprint 2 EVM. The Sprint 3 hours below were estimated from the measured size and testing work of each story, so that larger stories receive more hours.

| Story | Points | PV (h) | SLOC | Decisions | Paths | Tests | Estimated AC (h) | CV (h) | CPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| UR27 – Clear a bug assignment | 2 | 6 | 31 | 5 | 6 | 17 | 8 | −2 | 0.75 |
| UR28 – View bugs assigned to me | 2 | 6 | 13 | 1 | 2 | 10 | 5 | +1 | 1.20 |
| UR29 – Add a comment to a bug | 3 | 9 | 24 | 4 (one with 2 conditions) | 5 | 19 | 9 | 0 | 1.00 |
| UR30 – View bug comments | 2 | 6 | 14 | 2 | 3 | 12 | 6 | 0 | 1.00 |
| **Sprint 3 total** | **9** | **27** | **82** | **12** | **16** | **58** | **28** | **−1** | **0.96** |

SLOC, decisions and paths are measured from `sprint3/kalyan/implementation/`; the shared helper `_find_bug()` (3 SLOC) used by UR29 and UR30 is not included in the story rows. Tests are the specification-based, random-based and white-box tests for each story; the 2 concolic tests cover all four stories and are not split.

**Basis for the estimates:** UR27 has the most decisions and paths for a 2-point story (it validates the request three ways before the membership and bug checks), so it took more than its allowance. UR28 is a single membership check and one query, so it took less. UR29 has the most tests, including the compound comment check, and used its full 3-point allowance. UR30 reuses the bug check written for UR29.

## 5. Schedule Performance

| Sprint | PV (h) | EV (h) | SV (h) | SPI |
|---|---:|---:|---:|---:|
| Sprint 1 | 36 | 36 | 0 | 1.00 |
| Sprint 2 | 36 | 36 | 0 | 1.00 |
| Sprint 3 | 27 | 27 | 0 | 1.00 |
| **Cumulative (BAC)** | **99** | **99** | **0** | **1.00** |

All 33 points are earned. The Sprint 3 work was merged on 14 December 2026, before the Sprint 3 milestone date (3 January 2027). The sprint plan does not schedule work day by day within a sprint, so Sprint 3 PV is taken as its full sprint budget; on that basis the schedule is on plan.

## 6. Cost Performance

| Sprint | EV (h) | AC (h) | CV (h) | CPI | Cumulative EV | Cumulative AC | Cumulative CV | Cumulative CPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprint 1 | 36 | 34 | +2 | 1.06 | 36 | 34 | +2 | 1.06 |
| Sprint 2 | 36 | 32 | +4 | 1.13 | 72 | 66 | +6 | 1.09 |
| Sprint 3 | 27 | 28 | −1 | 0.96 | 99 | 94 | +5 | **1.05** |

## 7. Final Results

| Measure | Value |
|---|---:|
| Budget at Completion (BAC) | 99 h (33 points) |
| Planned Value (PV) | 99 h |
| Earned Value (EV) | 99 h |
| Actual Cost (AC, estimated) | 94 h |
| Schedule Variance (SV) | 0 h |
| Cost Variance (CV) | +5 h |
| SPI | 1.00 |
| CPI | 1.05 |
| Percent complete (EV / BAC) | 100% |

## 8. Interpretation

1. **Schedule:** SPI = 1.00 in every sprint. All 13 assigned stories were completed and tested within their planned sprints.
2. **Cost:** overall CPI = 1.05, so my work used about 5% fewer hours than budgeted (94 against 99).
3. **Sprint 3 was the only sprint slightly over budget** (CPI 0.96). Sprint 3 required more testing techniques than the earlier sprints (random-based testing, symbolic execution and concolic testing), and UR27 took 2 hours more than planned.
4. **Trend:** CPI moved from 1.06 to 1.13 and then 0.96. Sprint 2 benefited from reusing Sprint 1 code (`is_project_member()`, the bug-report validation); Sprint 3 added new testing work.
5. **Reliability:** the AC values are estimates, not timesheet records, so CPI should be treated as indicative.

## 9. Assumptions

- 3 hours per story point for all sprints.
- Story points as agreed in Planning Poker (`SPRINT_PLANNING_EVIDENCE.md`).
- A story counts as earned only when its implementation and passing tests are merged.
- Sprint 1 and 2 actual hours are unchanged from the Sprint 2 EVM; Sprint 3 actual hours are estimated as described in Section 4.

## 10. Data Sources

- Points: `SPRINT_PLANNING_EVIDENCE.md`, `USER_REQUIREMENTS.md`, `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- Sprint 1–2 actual hours: `sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md`
- Sprint 3 size and tests: `sprint3/kalyan/implementation/`, `sprint3/kalyan/results/SPRINT3_TEST_RESULTS.md`
- Completion: merged pull requests #44, #45, #73 and #74
