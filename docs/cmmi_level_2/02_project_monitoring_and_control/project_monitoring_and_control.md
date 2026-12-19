# CMMI Level 2 – Project Monitoring and Control (PMC)

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Project Monitoring and Control (PMC)  
**Review date:** 18 December 2026

## 1. Purpose

This document describes how the team monitored project progress against its established plan, identified deviations, managed risks and issues, and recorded corrective actions.

Project Monitoring and Control (PMC) ensured that project performance was reviewed against the approved scope, sprint plans, estimates, milestones and responsibilities.

The team used GitHub Projects, GitHub Issues, milestones, branches, commits, pull requests, testing records, burndown charts, velocity calculations and sprint reviews as monitoring mechanisms.

This document is an internal academic project record and does not claim formal CMMI certification or appraisal.

## 2. Monitoring Objectives

The project monitoring objectives were to:

- Track progress against the 40-user-story project baseline.
- Monitor sprint completion against planned story points.
- Review implementation, testing and integration progress.
- Identify schedule, effort, quality and resource deviations.
- Monitor risks, blockers and unresolved issues.
- Record corrective actions and follow up their completion.
- Maintain traceable evidence of monitoring decisions.
- Use review findings to improve project activities.

Monitoring information reflects available project records. Planned work, completed implementation, successful testing and formal acceptance are treated as distinct statuses.

## 3. Project Baseline and Sprint Status

The confirmed project allocation was 40 user stories and 109 story points.

| Sprint | Planned Stories | Planned Points | Completed Stories | Completed Points | Status |
|---|---:|---:|---:|---:|---|
| Sprint 1 | 14 | 34 | 14 | 34 | Completed |
| Sprint 2 | 13 | 35 | 13 | 35 | Completed |
| Sprint 3 | 13 | 40 | 13 | 40 | Implementation and testing completed |
| **Total** | **40** | **109** | **40** | **109** | **Completed** |

Sprint 1 ran from 2 November to 23 November 2026.

Sprint 2 ran from 24 November to 14 December 2026. The recorded team evidence indicates that assigned implementation and testing work was completed by 10 December.

Sprint 3 officially ran from 15 December 2026 to 3 January 2027. All assigned Sprint 3 implementation and testing work was completed by 18 December 2026. The official sprint end date remains 3 January 2027.

The team distinguished between:

- Completion of implementation work.
- Completion of individual testing.
- Completion of shared integration and regression testing.
- Pull request review and merge.
- GitHub issue closure.
- Verification against relevant acceptance criteria.

A closed milestone or merged pull request alone does not prove that every requirement has been independently verified.

## 4. Team Responsibilities and Monitoring Contributions

All four team members contributed to project delivery and monitoring activities according to their assigned responsibilities.

| Team member | Responsibilities and contributions |
|---|---|
| Chethan | CMMI Level 2 documentation and audit coordination, sprint burndown charts, team velocity monitoring, and assigned user-story implementation and testing. |
| Shashank | PERT time calculations, COCOMO I estimation, assigned user-story implementation and testing, and related estimation evidence. |
| Vaishnavi | PERT network diagram, critical path analysis, and assigned user-story implementation and testing. |
| Kalyan | Earned Value Management (EVM), COCOMO II estimation, and assigned user-story implementation and testing. |

These responsibilities identify the recorded contributions of each member. Individual evidence remains in the respective member and sprint folders. Team-level monitoring and testing evidence remains in the shared project documentation.

## 5. GitHub Issue and Sprint Board Monitoring

GitHub Issues recorded project tasks, requirements, responsibilities, progress and supporting evidence.

The GitHub Projects Scrum Board provided an overview of work that was not started, in progress, awaiting review or completed.

The team used issue and board information to:

- Review assigned responsibilities.
- Identify overdue or blocked tasks.
- Check whether implementation and testing evidence existed.
- Track work awaiting review or integration.
- Identify issues requiring status correction.
- Compare recorded progress with the sprint baseline.

Issue status was considered alongside implementation, testing and review evidence.

## 6. Schedule and Progress Monitoring

The team monitored progress using:

- Sprint start and end dates.
- GitHub milestones and issue activity.
- Commit history and branch activity.
- Pull request submission, review and merge history.
- Individual and shared test execution records.
- Burndown and velocity evidence.
- Team review and retrospective records.

Progress was compared with planned sprint activities and expected completion dates.

A commit or merge date may be later than the date on which the underlying work was completed. Monitoring records distinguish work completion from subsequent evidence upload, review or integration where the available records support that distinction.

The team reviewed schedule deviations and considered their effects on remaining work, dependencies, testing, documentation and submission activities.

## 7. Burndown Monitoring

Burndown charts monitor remaining sprint work against the planned sprint timeline.

The confirmed initial sprint baselines and completion checkpoints are:

| Sprint | Initial Story Points | Remaining at Completion |
|---|---:|---:|
| Sprint 1 | 34 | 0 |
| Sprint 2 | 35 | 0 |
| Sprint 3 | 40 | 0 |

The burndown charts and supporting evidence are maintained at:

**Sprint 1**
- `sprint1/burndown/Sprint1_Burndown_Chart.png`
- `sprint1/burndown/Sprint1_Burndown_Evidence.md`

**Sprint 2**
- `sprint2/burndown/Sprint2_Burndown_Chart.png`
- `sprint2/burndown/Sprint2_Burndown_Evidence.md`

**Sprint 3**
- `sprint3/burndown/Sprint3_Burndown_Chart.png`
- `sprint3/burndown/Sprint3_Burndown_Evidence.md`

Sprint 3 started with 40 planned story points and reached zero remaining points when completion was confirmed on 18 December 2026.

Historical daily actual remaining-work values were not retained for every sprint. The available evidence records confirmed starting and completion checkpoints rather than a complete contemporaneous daily progress history.

No missing daily values have been invented or interpolated as actual measurements.

The team uses the following relationship when calculating remaining work:

**Remaining Work = Initial Sprint Scope − Completed Sprint Work**

Approved scope changes must be recorded separately and reflected transparently in the measurement.

## 8. Team Velocity Monitoring

Team velocity is the number of story points completed during a sprint, based on completed user stories.

The final three-sprint team velocity evidence records:

| Sprint | Planned Points | Completed Points | Recorded Velocity |
|---|---:|---:|---:|
| Sprint 1 | 34 | 34 | 34 |
| Sprint 2 | 35 | 35 | 35 |
| Sprint 3 | 40 | 40 | 40 |
| **Total** | **109** | **109** | **109** |

Average velocity across the three sprints:

**(34 + 35 + 40) / 3 = 36.33 story points**

The existing evidence is maintained in:

- `docs/measurement/velocity/Team_Velocity_Chart.png`
- `docs/measurement/velocity/Team_Velocity_Evidence.md`

The velocity figures represent historical completed work. They are not a guarantee of future delivery capacity.

## 9. Estimation and Performance Monitoring

The team monitored estimation and performance through assigned measurement activities.

| Team member | Monitoring or estimation activity | Evidence location |
|---|---|---|
| Chethan | Sprint burndown and team velocity | `sprint3/burndown/` and `docs/measurement/velocity/` |
| Shashank | PERT calculations and COCOMO I | `sprint2/shashank/pert/` and `sprint2/shashank/cocomo/` |
| Vaishnavi | PERT network diagram and critical path | `sprint2/vaishnavi/pert/` |
| Kalyan | EVM and COCOMO II | `sprint2/kalyan/` and relevant Sprint 3 measurement evidence |

Detailed calculations, assumptions and limitations are maintained in the respective evidence files. This PMC document summarises the monitoring responsibilities rather than replacing those calculations.

## 10. Implementation and Integration Monitoring

Implementation was monitored using allocated user stories, acceptance criteria, implementation files, commits, branches and pull requests.

The integrated application is maintained at:

`src/main.py`

The repository integration history includes:

- PR #80 – Sprint 3 review and retrospective.
- PR #81 – shared application and defect fixes.
- PR #82 – Chethan's Sprint 3 implementation and testing evidence.
- PR #85 – Shashank's Sprint 3 implementation.
- PR #86 – updated PERT and COCOMO I evidence.

The team maintained separate individual implementation and testing evidence for all four members.

The assigned user-story implementation and testing work was completed across all three sprints. Individual implementation details and test records are retained in the corresponding member folders under `sprint1/`, `sprint2/` and `sprint3/`.

Implementation is not considered fully verified solely because code has been committed. Relevant acceptance criteria, tests and integration evidence must also be considered.

## 11. Testing Monitoring

Testing progress was monitored using test cases, execution results, defect regression tests, integration tests and available coverage evidence.

The integrated application regression record reports:

| Measure | Result |
|---|---:|
| Tests passed | 416 |
| Failures | 0 |
| Errors | 0 |
| Repository commit | `bb3add1` |
| Execution date | 15 December 2026 |

This is a recorded integrated regression execution.

Shashank's later Sprint 3 testing record separately reports 11 tests passed. This execution is not included in the earlier 416-test regression total.

The team's shared testing monitoring also considered:

- Black-box specification-based testing.
- Black-box random-based testing.
- White-box testing.
- Integration and regression testing.
- Symbolic execution and concolic testing.
- Requirement-to-test traceability.
- Test pass rates and code coverage.

The team-level testing evidence is maintained in:

- `team_testing/FINAL_TESTING_EVIDENCE.md`
- `team_testing/results/`
- `team_testing/white_box/`
- `team_testing/symbolic_execution/`
- `team_testing/concolic_testing/`

Individual testing evidence remains in each member's own sprint folders. Individual test totals are not combined with shared team test results as one test execution.

The assignment's stated 85% test pass-rate and 85% average code-coverage targets must be evaluated using the relevant actual reports. Passing test runs alone do not establish that every coverage target has been achieved.

## 12. Risk and Issue Monitoring

The team monitored risks and issues that could affect scope, schedule, effort, quality and completion.

| Risk or issue | Monitoring approach | Corrective response |
|---|---|---|
| Delayed implementation | Issue status and sprint progress review | Resolve blockers and review workload |
| Unclear requirements | Requirements and acceptance-criteria review | Clarify and update requirement records |
| Integration defects | Pull requests and integration tests | Fix defects and rerun affected tests |
| Insufficient test evidence | Test records and coverage reports | Add tests and retain execution evidence |
| Incomplete documentation | Documentation review and audit | Update affected records and verify them |
| Uneven workload | Story allocation and progress review | Discuss and agree workload changes |
| Inconsistent estimates | Planning and measurement reconciliation | Confirm the authoritative estimate |
| Missing historical measurements | Evidence review | Record the limitation and avoid fabricated values |
| Incomplete GitHub issue updates | Issue and milestone review | Reconcile status with actual evidence |

Risks and issues were considered during project monitoring and documentation review. Historical limitations remain recorded where they cannot be corrected retrospectively.

## 13. Corrective Action and Change Control

When monitoring identified a deviation, the team used the following corrective-action approach:

1. Record the deviation and its supporting evidence.
2. Identify its cause and assess its impact.
3. Determine whether scope, schedule, effort, quality or resources are affected.
4. Discuss the issue with the relevant team members.
5. Agree an appropriate corrective action and responsibility.
6. Update affected GitHub issues and project records.
7. Review whether the corrective action was effective.
8. Retain the decision and supporting evidence.

Corrective actions included clarifying documentation, correcting defects, adding tests, updating measurements and reconciling project records.

Changes affecting requirements or the project baseline were also considered under the Requirements Management and Configuration Management processes.

## 14. Sprint Reviews and Retrospectives

Sprint reviews assessed progress against planned work and considered:

- Completed user stories.
- Implementation and integration evidence.
- Individual and shared testing results.
- Burndown and velocity measurements.
- Risks, blockers and defects.
- Workload distribution.
- Corrective actions and lessons learned.

Review outcomes were recorded in the relevant sprint and project documentation.

Historical sprint results were retained. Later evidence uploads or corrections do not replace or misrepresent original completion dates and measurements.

## 15. Supporting Evidence

The following records support Project Monitoring and Control:

- `docs/cmmi_level_2/02_project_monitoring_and_control/monitoring_evidence.md`
- `docs/cmmi_level_2/03_project_planning/project_planning.md`
- `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- `USER_REQUIREMENTS.md`
- GitHub milestones, issues and Scrum Board.
- Git branches, commits and pull request history.
- Sprint 1, Sprint 2 and Sprint 3 burndown evidence.
- Team velocity chart and evidence.
- Individual sprint implementation and test records.
- Shared application and integration test results.
- Sprint review and retrospective records.
- Risk, issue and corrective-action records.

The supporting evidence and its limitations are described in `monitoring_evidence.md`.

## 16. Evidence Limitations and Monitoring Actions

| ID | Evidence limitation or monitoring consideration | Recorded position |
|---|---|---|
| PMC-A01 | Historical daily actual burndown values were not retained for every sprint | Limitation documented; confirmed checkpoints retained |
| PMC-A02 | Sprint 3 completion occurred before its official end date | Completion recorded as 18 December 2026; official end date retained |
| PMC-A03 | Integrated regression and later individual testing occurred separately | Execution records kept separate |
| PMC-A04 | GitHub issue closure and requirement acceptance are distinct | Completion claims based on available implementation and testing evidence |

No missing historical measurements have been reconstructed as actual data. The available project monitoring evidence has been reconciled with the final three-sprint results.

## 17. Conclusion

The team used GitHub tracking, commits, pull requests, testing records, burndown charts, velocity calculations and team reviews to monitor performance against its project plan.

All 40 planned user stories and 109 story points were completed across three sprints.

The monitoring record recognises the contributions of all four team members and preserves the distinction between team-level evidence and individual implementation, testing and estimation records.

The Project Monitoring and Control documentation has been updated to reflect the completed project and the available supporting evidence.