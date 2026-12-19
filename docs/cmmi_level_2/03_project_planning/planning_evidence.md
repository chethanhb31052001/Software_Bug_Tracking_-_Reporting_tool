# Project Planning – Supporting Evidence

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Project Planning (PP)  
**Review date:** 18 December 2026

## 1. Project Selection and Scope

The team selected the Software Bug Tracking and Reporting Tool for the CO7095 group assignment.

The project scope covers the development, testing and reporting functionality defined in the agreed user requirements.

Evidence:

- GitHub Issue #1 – Confirm project choice and scope.
- GitHub Pull Request #15 – Repository setup and initial project structure.
- Team discussions through Microsoft Teams.
- Project repository and coursework documentation.

## 2. Requirements Planning

The project requirements are documented in `USER_REQUIREMENTS.md`.

The requirements baseline contains 40 user stories (UR01–UR40), including descriptions, acceptance criteria, owners and planned sprint allocations.

Evidence:

- `USER_REQUIREMENTS.md`.
- GitHub Pull Request #18 – Requirements Management documentation.
- GitHub commit `e1ad907`.
- `docs/cmmi_level_2/01_requirements_management/requirements_management.md`.

The requirements allocation is also reviewed in the Requirements Management process area.

## 3. Sprint Planning and Baseline

The project was divided into three planned sprints.

| Sprint | Planned Stories | Planned Story Points |
|---|---:|---:|
| Sprint 1 | 14 | 34 |
| Sprint 2 | 13 | 35 |
| Sprint 3 | 13 | 40 |
| **Total** | **40** | **109** |

The total planned project baseline is 40 user stories and 109 story points.

The sprint periods were:

- Sprint 1: 2 November – 23 November 2026.
- Sprint 2: 24 November – 14 December 2026.
- Sprint 3: 15 December 2026 – 3 January 2027.

Assigned implementation and testing work for Sprint 3 was completed by 18 December 2026. This does not change the official sprint end date.

The baseline was used in project planning and measurement records. Changes to the baseline must be agreed and documented rather than silently changing historical estimates.

Evidence:

- GitHub sprint milestones.
- GitHub Scrum board.
- Sprint planning records.
- User story allocation in `USER_REQUIREMENTS.md`.
- Sprint burndown and velocity evidence.

## 4. Team Responsibilities and Resource Allocation

The four team members were assigned user stories and additional coursework responsibilities.

| Team member | Sprint 1 stories | Sprint 2 stories | Sprint 3 stories | Total stories |
|---|---:|---:|---:|---:|
| Chethan | 3 | 3 | 3 | 9 |
| Shashank | 3 | 3 | 3 | 9 |
| Vaishnavi | 3 | 3 | 3 | 9 |
| Kalyan | 5 | 4 | 4 | 13 |
| **Total** | **14** | **13** | **13** | **40** |

Additional responsibilities were distributed as follows:

| Team member | Additional planning and measurement responsibilities |
|---|---|
| Chethan | CMMI documentation and audit coordination, sprint burndown charts and team velocity evidence. |
| Shashank | PERT time calculations and COCOMO I estimation. |
| Vaishnavi | PERT network diagram and critical path analysis. |
| Kalyan | Earned Value Management (EVM) and COCOMO II estimation. |

The user-story allocation is maintained in `USER_REQUIREMENTS.md`.

Evidence:

- Requirements allocation table.
- GitHub issue assignments.
- Scrum board.
- Individual sprint contribution documentation.
- Estimation and measurement records maintained by the responsible members.

Story counts identify allocated work but do not independently establish equal workload or completed implementation.

## 5. Planning Poker and Estimation

The team used Planning Poker to estimate the effort and complexity of the user stories.

The recorded estimation scale is:

| Story points | Meaning |
|---|---|
| 1 | Very simple |
| 2 | Simple |
| 3 | Moderate |
| 4 | Complex or highly important |

The agreed sprint estimates are:

- Sprint 1: 34 story points.
- Sprint 2: 35 story points.
- Sprint 3: 40 story points.
- Overall: 109 story points.

Evidence:

- Sprint planning records.
- Individual member votes, where retained.
- Agreed story-point estimates.
- User story allocation records.

The agreed sprint baseline is the authoritative project-level planning measure. Individual estimation records and any assumptions are retained separately.

## 6. Project Resources

The project used the following resources:

- Python for application development.
- PyCharm and the development environments used by team members.
- Git and GitHub for version control and collaboration.
- GitHub Issues, milestones and Projects for work tracking.
- Python unittest for automated testing.
- Coverage.py for test coverage measurement where applicable.
- Project documentation and evidence records.
- Microsoft Teams for team communication.

Evidence:

- Project repository.
- Project `README.md`.
- Source code and test directories.
- Individual implementation and testing records.
- GitHub pull requests and commits.

## 7. Project Risks and Mitigation

The team identified risks relating to:

- Uneven workload distribution.
- Incomplete understanding of requirements.
- Implementation delays.
- Insufficient test coverage.
- Integration issues between individual contributions.
- Inconsistent estimates and project records.
- Missing assessment evidence or incomplete documentation.

Mitigation activities included assigning requirement ownership, planning work by sprint, using GitHub for progress tracking, reviewing pull requests, executing automated tests and maintaining supporting documentation.

Evidence:

- Project risk and mitigation table in `project_planning.md`.
- Sprint planning records.
- GitHub issue and project board status.
- Pull request and testing evidence.

## 8. Estimation and Project Measurement Evidence

The following estimation and monitoring activities have supporting records. Their scope, status and limitations are recorded below.

### 8.1 PERT Estimation

Evidence:

- `sprint2/shashank/pert/PERT_TIME_CALCULATIONS.md`
- `sprint2/vaishnavi/PERT_EVIDENCE.md`

Shashank prepared the PERT time calculations, while Vaishnavi prepared the PERT network diagram and critical path evidence.

The documented critical path is:

**A–B–D–E–F–G**

The reported expected duration for this path is approximately 17.51 working days. The alternative path through activity C is approximately 17.34 working days, giving approximately 0.17 working days of float.

Limitations:

- The PERT results are planning estimates based on documented activity-duration and dependency assumptions.
- They are not historical actual completion times.
- The figures should be interpreted using the assumptions and rounding recorded in the individual PERT evidence.

### 8.2 COCOMO I Estimation

Evidence:

- `sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md`

Shashank's updated COCOMO I evidence reports:

| Measure | Recorded result |
|---|---:|
| Source size | 3.224 KSLOC |
| Estimated effort | 8.20 person-months |
| Estimated development time | 5.56 months |
| Estimated average staffing | 1.47 persons |

The estimate uses the documented COCOMO I assumptions and source-size measurement.

Limitations:

- The measured source scope includes duplicated shared and individual implementation modules.
- The reported size must not be interpreted as the number of unique application source lines.
- The effort, duration and staffing values are model estimates, not actual recorded project effort or staffing.

### 8.3 COCOMO II Estimation

Evidence:

- `sprint2/kalyan/cocomo/COCOMO_II_ESTIMATION.md`
- `sprint3/kalyan/cocomo/COCOMO_II_FINAL_ESTIMATION.md`

Kalyan maintained the COCOMO II estimation evidence.

The earlier Sprint 2 estimate reported 1.392 KSLOC for its specified shared Flask application scope. The later final-scope estimate reported 2.948 KSLOC using its documented measurement script and source-code scope.

The measurements use different source-code scopes and must not be treated as directly equivalent.

Limitations:

- The source-code scope and measurement baseline must be considered when comparing the estimates.
- The reported size includes the scope defined by the corresponding measurement evidence.
- Nominal cost-driver assumptions are model inputs, not actual recorded project effort.
- Shared and individual implementation modules may overlap, so source-size results must be interpreted using the documented scope.

### 8.4 Earned Value Management

Evidence:

- `sprint2/kalyan/evm/TEAM_EVM_SPRINT1_SPRINT2.md`
- `sprint2/kalyan/evm/EARNED_VALUE_MANAGEMENT.md`
- `sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md`

The team EVM record covers Sprint 1 and Sprint 2, representing 27 stories and 69 story points.

The team calculation uses its documented conversion assumption of 3 hours per story point:

| Measure | Recorded result |
|---|---:|
| Planned Value (PV) | 207 hours |
| Earned Value (EV) | 207 hours |
| Actual Cost (AC) | 208 estimated hours |
| Schedule Variance (SV) | 0 hours |
| Cost Variance (CV) | -1 hour |
| Schedule Performance Index (SPI) | 1.00 |
| Cost Performance Index (CPI) | Approximately 0.995 |

Kalyan's final three-sprint EVM is a separate individual measurement record. It reports a 99-hour budget and planned/earned value, retrospective estimated actual cost of 94 hours, schedule variance of 0, cost variance of +5 hours, SPI of 1.00 and CPI of approximately 1.05.

The team EVM and Kalyan's individual EVM have different scopes and must not be combined as one calculation.

Limitations:

- Actual Cost values are retrospective estimates rather than timesheet records.
- The calculations depend on their documented story-point-to-hour assumptions.
- Individual and team EVM results represent different scopes.

### 8.5 Sprint Burndown Evidence

Evidence:

**Sprint 1**
- `sprint1/burndown/Sprint1_Burndown_Chart.png`
- `sprint1/burndown/Sprint1_Burndown_Evidence.md`

**Sprint 2**
- `sprint2/burndown/Sprint2_Burndown_Chart.png`
- `sprint2/burndown/Sprint2_Burndown_Evidence.md`

**Sprint 3**
- `sprint3/burndown/Sprint3_Burndown_Chart.png`
- `sprint3/burndown/Sprint3_Burndown_Evidence.md`

The recorded sprint results are:

| Sprint | Initial story points | Completed story points | Remaining at completion |
|---|---:|---:|---:|
| Sprint 1 | 34 | 34 | 0 |
| Sprint 2 | 35 | 35 | 0 |
| Sprint 3 | 40 | 40 | 0 |

Sprint 3 started with 40 planned story points and reached zero remaining points when completion was confirmed on 18 December 2026.

Limitations:

- Historical daily actual remaining-work values were not retained for every sprint.
- The available charts and evidence record confirmed checkpoints rather than a complete contemporaneous daily progress history.
- Missing daily values have not been invented or reconstructed as actual measurements.

### 8.6 Team Velocity Evidence

Evidence:

- `docs/measurement/velocity/Team_Velocity_Chart.png`
- `docs/measurement/velocity/Team_Velocity_Evidence.md`

The final team velocity evidence records:

| Sprint | Completed stories | Completed story points |
|---|---:|---:|
| Sprint 1 | 14 | 34 |
| Sprint 2 | 13 | 35 |
| Sprint 3 | 13 | 40 |
| **Total** | **40** | **109** |

Average velocity across the three sprints:

**(34 + 35 + 40) / 3 = 36.33 story points per sprint**

The three-sprint comparison records completed work and provides a historical measurement of team velocity. It is not a guarantee of future delivery capacity.

## 9. Project Planning Review and Control

Project planning evidence was reviewed against the agreed scope, sprint allocation, estimated effort, resource responsibilities and actual project progress.

The review considered:

- Whether planned sprint work had been completed.
- Whether implementation and testing evidence was available.
- Whether actual progress differed from the original plan.
- Whether project estimates and assumptions remained appropriate.
- Whether risks or resource constraints required action.
- Whether changes to requirements or estimates affected the baseline.

Historical evidence remains distinguishable from later documentation updates. For example, a pull request merged after a sprint does not automatically mean that the underlying implementation was completed after that sprint.

The team recorded significant planning changes, review decisions and corrective actions in the relevant project records.

## 10. Evidence Limitations and Improvement Considerations

The following limitations are retained for transparent interpretation of the planning evidence:

| ID | Limitation or consideration | Recorded position |
|---|---|---|
| PP-A01 | Historical daily burndown values were not retained for every sprint | Confirmed checkpoints retained; no daily actual values invented |
| PP-A02 | PERT depends on estimated activity durations and dependencies | Assumptions retained in the individual PERT evidence |
| PP-A03 | COCOMO I source size includes duplicated shared and individual modules | Scope limitation documented |
| PP-A04 | COCOMO II measurements use different source-code scopes | Each estimate is interpreted using its own documented scope |
| PP-A05 | EVM Actual Cost is retrospective | Estimated values are not represented as timesheet records |
| PP-A06 | Team and individual EVM records cover different scopes | Calculations are maintained separately |
| PP-A07 | Individual and shared testing evidence have separate reporting scopes | Test totals are not combined into one execution |

These are documented evidence limitations and interpretation considerations. They do not indicate that the completed Sprint 3 burndown, three-sprint velocity, PERT, COCOMO or EVM evidence is still outstanding.

## 11. Project Planning Conclusion

The project has an identified scope of 40 user stories, allocated across three sprints with a total planned baseline of 109 story points.

Planning evidence includes requirements allocation, team responsibilities, Planning Poker estimates, risk records, PERT calculations, COCOMO estimates, EVM calculations, burndown evidence for all three sprints and the final three-sprint team velocity comparison.

The evidence records the contributions of all four team members while maintaining the distinction between team-level measurements and individual estimation records.

Known measurement assumptions and historical evidence limitations are explicitly documented. This document records the project's Project Planning practices and available supporting evidence.