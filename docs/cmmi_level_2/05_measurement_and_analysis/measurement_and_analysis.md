# Measurement and Analysis

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Measurement and Analysis (MA)  
**Review date:** 19 December 2026  
**Project status:** Three development sprints completed

## 1. Purpose

This document records the measurement and analysis activities used to monitor the Software Bug Tracking and Reporting Tool project.

Measurements cover project progress, sprint velocity, burndown, estimation, earned value, source-code size and software testing. The purpose is to provide objective evidence for project monitoring, support planning decisions and identify measurement limitations.

This is a team-level document covering the measurement contributions and evidence of all four team members. Individual measurements are identified separately from team-level results.

## 2. Project Measurement Scope

The project was planned and delivered across three development sprints by four team members.

| Sprint | Planned stories | Completed stories | Planned points | Completed points |
|---|---:|---:|---:|---:|
| Sprint 1 | 14 | 14 | 34 | 34 |
| Sprint 2 | 13 | 13 | 35 | 35 |
| Sprint 3 | 13 | 13 | 40 | 40 |
| **Total** | **40** | **40** | **109** | **109** |

All 40 planned user stories and all 109 planned story points were completed.

Sprint 3's confirmed completion date was 18 December 2026. Its official sprint period remained 15 December 2026 to 3 January 2027. These dates are recorded separately.

## 3. Measurement Definitions

| Measure | Definition |
|---|---|
| Story completion | Number of planned user stories completed |
| Story points | Agreed Planning Poker estimate for completed work |
| Team velocity | Story points completed during a sprint |
| Burndown | Remaining planned work compared with the ideal progress line |
| PV | Planned Value |
| EV | Earned Value |
| AC | Actual Cost |
| SV | Schedule Variance (EV − PV) |
| CV | Cost Variance (EV − AC) |
| SPI | Schedule Performance Index (EV / PV) |
| CPI | Cost Performance Index (EV / AC) |
| KSLOC | Thousands of source lines of code |

## 4. Team Velocity Analysis

The team velocity evidence records the planned and completed story points for all three sprints.

| Sprint | Completed points | Achievement |
|---|---:|---:|
| Sprint 1 | 34 | 100% |
| Sprint 2 | 35 | 100% |
| Sprint 3 | 40 | 100% |
| **Total** | **109** | **100%** |

Average velocity:

\[
(34+35+40)/3 = 36.33
\]

**Average team velocity: 36.33 story points per sprint.**

The team completed all planned points in each sprint. Velocity increased from 34 points in Sprint 1 to 40 points in Sprint 3.

**Evidence:**
- `docs/measurement/velocity/Team_Velocity_Evidence.md`
- `docs/measurement/velocity/Team_Velocity_Chart.png`

Velocity is a historical measure of completed work. It is useful for understanding delivery performance but does not guarantee future sprint performance.

## 5. Burndown Analysis

### 5.1 Sprint 1 and Sprint 2

The original burndown records are retained:

- Sprint 1 baseline: 34 story points.
- Sprint 2 baseline: 35 story points.
- Both sprints reached zero remaining planned work at completion.

**Evidence:**
- `sprint1/burndown/Sprint1_Burndown_Chart.png`
- `sprint1/burndown/Sprint1_Burndown_Evidence.md`
- `sprint2/burndown/Sprint2_Burndown_Chart.png`
- `sprint2/burndown/Sprint2_Burndown_Evidence.md`

Daily actual remaining-work values were not retained for these historical sprints. No missing values have been fabricated or interpolated.

### 5.2 Sprint 3

- Planned work: 40 story points.
- Completed work: 40 story points.
- Remaining work: 0 story points.
- Confirmed completion date: 18 December 2026.
- Official sprint end: 3 January 2027.

The Sprint 3 evidence records the starting baseline and confirmed completion checkpoint. Daily actual remaining-work values were not retained, so only confirmed actual checkpoints are represented.

**Evidence:**
- `sprint3/burndown/Sprint3_Burndown_Chart.png`
- `sprint3/burndown/Sprint3_Burndown_Evidence.md`

## 6. PERT and Critical Path Analysis

PERT was used to estimate activity durations and identify the proposed critical path.

The calculation uses:

\[
TE = \frac{O+4M+P}{6}
\]

The documented critical path is:

**A → B → D → E → F → G**

| Measure | Result |
|---|---:|
| Critical path expected duration | 17.51 working days |
| Alternative path through activity C | 17.34 working days |
| Approximate float for activity C | 0.17 working days |

The estimates are working planning estimates, not historical measurements of actual task durations. The PERT network is a simplified project-level model and does not replace the approved three-sprint calendar.

**Evidence:**
- `sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md`
- `sprint2/vaishnavi/PERT_EVIDENCE.md`

Shashank maintained the PERT time calculations, while Vaishnavi maintained the network diagram and critical-path evidence.

## 7. COCOMO Estimation

### 7.1 COCOMO I

The Basic COCOMO I calculation uses the measured source-code size recorded in the estimation evidence.

| Measure | Result |
|---|---:|
| Measured source size | 3.224 KSLOC |
| Estimated effort | 8.20 person-months |
| Estimated development time | 5.56 months |
| Average staffing | 1.47 persons |

The Organic mode is used as a modelling assumption.

The measurement includes the shared application and individual implementation modules. Some individual modules contain functionality also represented in the shared application. Therefore, the measured size includes parallel implementations and must not be interpreted as 3.224 KSLOC of entirely unique functionality.

These are model-derived estimates, not actual recorded effort or elapsed project duration.

**Evidence:**
- `sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md`
- `sprint3/kalyan/cocomo/measure_size.py`
- `sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt`

### 7.2 COCOMO II

COCOMO II estimation evidence is maintained separately in Kalyan's project estimation documents.

The recorded source-size measurements use different scopes:

| Evidence | Measured size |
|---|---:|
| Sprint 2 estimation | 1.392 KSLOC |
| Final-scope estimation | 2.948 KSLOC |

The two measurements should not be treated as directly comparable without considering their different source scopes and assumptions.

COCOMO II outputs are model estimates, not actual recorded team effort.

**Evidence:**
- `sprint2/kalyan/cocomo/COCOMO_II_ESTIMATION.md`
- `sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md`

## 8. Earned Value Management

Earned Value Management evidence is maintained at both team and individual levels. These records must not be treated as interchangeable.

### 8.1 Team EVM

The team EVM evidence for Sprints 1 and 2 is retained in:

- `sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`

The historical team calculation uses a common rate of three person-hours per story point.

| Measure | Team result |
|---|---:|
| Stories covered | 27 |
| Story points | 69 |
| Planned Value | 207 hours |
| Earned Value | 207 hours |
| Actual Cost (estimated) | 208 hours |
| Schedule Variance | 0 hours |
| Cost Variance | -1 hour |
| SPI | 1.00 |
| CPI | Approximately 0.995 |

The AC figure is a retrospective estimate because the team did not maintain timesheets. This historical calculation covers Sprints 1 and 2 and is not presented as a newly measured three-sprint team EVM.

### 8.2 Individual EVM

Kalyan's final individual EVM covers his assigned work across all three sprints.

| Measure | Final individual result |
|---|---:|
| Budget at Completion | 99 hours |
| Planned Value | 99 hours |
| Earned Value | 99 hours |
| Actual Cost (estimated) | 94 hours |
| Schedule Variance | 0 hours |
| Cost Variance | +5 hours |
| SPI | 1.00 |
| CPI | 1.05 |
| Completion | 100% |

The actual-cost figures are retrospective estimates, not timesheet records. These results describe Kalyan's individual assigned work and must not be reported as the team's overall EVM result.

**Evidence:**
- `sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`
- `sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md`

## 9. Software Testing Measurements

Testing evidence is maintained separately for individual contributions and team-level testing.

### 9.1 Integrated regression evidence

The recorded integrated regression run was executed against repository `main` at commit `bb3add1` on 15 December 2026.

The detailed regression record contains the following test groups:

| Test group | Tests passed |
|---|---:|
| Shared application tests | 56 |
| Team acceptance tests | 60 |
| Shared application UR27–UR30 tests | 13 |
| Sprint 1–3 integration tests | 7 |
| **Subtotal of listed groups** | **136** |

A separate broader regression summary records **416 tests passed, with zero failures and zero errors**. The 136 subtotal above represents the specifically listed groups and should not be added to the 416 result as though they were separate additional tests.

This is historical regression evidence, not a new execution against the later repository commit.

Shashank's Sprint 3 implementation was subsequently verified through a separate test execution:

- Tests passed: 11.
- Failures: 0.
- Errors: 0.

The subsequent 11 tests are not included in the earlier 416-test result.

**Evidence:**
- `sprint3/kalyan/integration/DEFECT_FIX_REGRESSION_RUN.txt`
- Shashank's Sprint 3 individual test execution records.

### 9.2 Team testing techniques

The team-level testing evidence includes:

- Black-box testing: 57 tests passed.
- White-box testing: 57 tests passed.
- White-box coverage: 94%.
- Statement coverage record: 743 statements, 34 missed.
- Branch coverage record: 306 branches, 34 partial.
- Symbolic execution using CrossHair 0.0.118, with partial results documented.
- Concolic testing using a targeted Z3 path-flip test for `verify_password(password, stored_hash)`.

The symbolic and concolic evidence is reported according to the actual scope and outcomes of those techniques. Partial symbolic execution results are not represented as complete symbolic coverage.

**Evidence:**
- `team_testing/FINAL_TESTING_EVIDENCE.md`
- `team_testing/results/TEAM_BLACK_BOX_TEST_RUN.txt`
- `team_testing/white_box/TEAM_WHITE_BOX_TESTING.md`
- `team_testing/symbolic_execution/TEAM_SYMBOLIC_EXECUTION_REPORT.md`
- `team_testing/symbolic_execution/TEAM_SYMBOLIC_EXECUTION_RUN.txt`
- `team_testing/concolic_testing/TEAM_CONCOLIC_TESTING_REPORT.md`
- `team_testing/results/TEAM_CONCOLIC_TEST_RUN.txt`

### 9.3 Individual testing evidence

Individual testing results are retained in each member's sprint evidence folders.

| Team member | Sprint 1 | Sprint 2 | Sprint 3 | Total |
|---|---:|---:|---:|---:|
| Chethan | 15 | 13 | 45 | 73 |
| Shashank | 13 | 11 | 11 | 35 |
| Vaishnavi | 19 | 21 | 30 | 70 |
| Kalyan | 30 | 23 | 60 | 113 |

These are individual testing totals. They are not added to the team-only testing results or the integrated regression result.

Individual evidence locations:

- Chethan: `sprint1/chethan/`, `sprint2/chethan/`, `sprint3/chethan/`
- Shashank: `sprint1/shashank/`, `sprint2/shashank/`, `sprint3/shashank/`
- Vaishnavi: `sprint1/vaishnavi/`, `sprint2/vaishnavi/`, `sprint3/vaishnavi/`
- Kalyan: `sprint1/kalyan/`, `sprint2/kalyan/`, `sprint3/kalyan/`

Individual test totals and coverage results remain attributable to their original contributors and execution records.

## 10. Measurement Responsibilities

| Contributor | Measurement responsibilities |
|---|---|
| Chethan | Team velocity and burndown evidence; individual implementation, testing and coverage evidence |
| Shashank | PERT calculations and COCOMO I estimation; individual implementation and testing evidence |
| Vaishnavi | PERT network and critical-path evidence; individual implementation and testing evidence |
| Kalyan | COCOMO II and individual EVM evidence; individual implementation and testing evidence |

Team-level testing and integrated regression evidence are maintained separately from individual evidence.

## 11. Measurement Limitations

The following limitations are recorded to ensure that measurements are interpreted correctly.

| ID | Limitation | Treatment |
|---|---|---|
| MA-A01 | Daily actual burndown values for Sprint 1 and Sprint 2 were not retained. | Historical evidence preserved; no fabricated values added. |
| MA-A02 | Sprint 3 daily actual burndown values were not retained. | Confirmed start and completion checkpoints recorded. |
| MA-A03 | PERT activity durations are estimates rather than actual measured durations. | Retained as planning estimates. |
| MA-A04 | COCOMO I source measurement includes overlapping individual and shared implementations. | Scope and duplication limitation documented. |
| MA-A05 | COCOMO estimates are model outputs, not actual effort records. | Estimates distinguished from actual project performance. |
| MA-A06 | EVM actual-cost values are retrospective estimates because timesheets were not maintained. | AC and CPI identified as indicative. |
| MA-A07 | Historical team EVM evidence covers Sprints 1 and 2; Kalyan's final three-sprint EVM is individual. | Measurement scopes remain separate. |
| MA-A08 | The original regression evidence and subsequent Shashank Sprint 3 verification are separate executions. | Results reported separately. |
| MA-A09 | Individual and team testing evidence is stored in separate locations. | Original ownership and evidence locations retained. |

These are documented measurement limitations, not claims that project implementation or testing remains incomplete.

## 12. Conclusion

The project completed all 40 planned user stories and 109 planned story points across three sprints.

Team velocity, burndown, PERT, COCOMO, EVM and software testing evidence have been recorded with their relevant assumptions and limitations.

The measurement records distinguish team-level results from individual contributions and historical test executions from subsequent verification.

**Measurement and Analysis status: Completed.**