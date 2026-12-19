# Project Monitoring and Control – Evidence

**Module:** CO7095 – Software Measurement and Quality Assurance  
**Project:** Software Bug Tracking and Reporting Tool  
**Review date:** 18 December 2026  
**Repository:** `chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool`  
**Latest repository commit reviewed:** `c4b8536`

## 1. Purpose

This document records the team's monitoring and control evidence across the three project sprints. It summarises planned and completed work, sprint progress, team responsibilities, monitoring artefacts, implementation and testing status, and identified evidence limitations.

Individual implementation, testing and estimation records remain in the relevant team members' sprint folders. This document provides a team-level overview and references those records without combining individual test results into team testing totals.

## 2. Project Baseline and Sprint Progress

The project baseline consisted of 40 user stories and 109 story points across three sprints.

| Sprint | Planned user stories | Planned story points | Completion status |
|---|---:|---:|---|
| Sprint 1 | 14 | 34 | Completed |
| Sprint 2 | 13 | 35 | Completed |
| Sprint 3 | 13 | 40 | Implementation and testing completed |
| **Total** | **40** | **109** | **Completed** |

Sprint 3 officially runs from 15 December 2026 to 3 January 2027. The assigned implementation and testing work was completed by 18 December 2026; this does not change the official sprint end date.

## 3. Team Responsibilities and Monitoring Contributions

The four team members contributed to project execution and monitoring as follows.

| Team member | Responsibilities and contributions |
|---|---|
| Chethan | CMMI Level 2 documentation and audit coordination, sprint burndown charts, team velocity monitoring, and assigned user-story implementation and testing. |
| Shashank | PERT time calculations, COCOMO I estimation, assigned user-story implementation and testing, and maintenance of related estimation evidence. |
| Vaishnavi | PERT network diagram, critical path analysis, and assigned user-story implementation and testing. |
| Kalyan | Earned Value Management (EVM), COCOMO II estimation, and assigned user-story implementation and testing. |

The responsibilities above distinguish each member's contribution. They do not imply that every member performed every monitoring or estimation activity.

## 4. Sprint Monitoring and Completion

### Sprint 1

- Planned scope: 14 user stories and 34 story points.
- Status: Completed.
- Individual implementation and testing evidence is retained in the respective Sprint 1 member folders.
- Sprint 1 burndown evidence is retained in the sprint burndown records.
- Historical daily actual burndown values were not retained; the available evidence records the documented checkpoints.

### Sprint 2

- Planned scope: 13 user stories and 35 story points.
- Status: Completed.
- Completion was confirmed during the sprint, with the official sprint period ending on 14 December 2026.
- Individual implementation and testing evidence is retained in the respective Sprint 2 member folders.
- Sprint 2 burndown evidence is retained in the sprint burndown records.
- Historical daily actual burndown values were not retained; the available evidence records the documented checkpoints.

### Sprint 3

- Planned scope: 13 user stories and 40 story points.
- Official sprint period: 15 December 2026 – 3 January 2027.
- Assigned implementation and testing work was completed by 18 December 2026.
- Individual implementation and testing evidence is retained in the respective Sprint 3 member folders.
- The Sprint 3 burndown evidence records the initial 40 story points and final completion of 0 remaining points on 18 December 2026.
- Daily actual burndown values were not retained, so no intermediate daily values have been reconstructed or invented.

Sprint 3 implementation and testing completion is therefore recorded separately from the official sprint end date.

## 5. Team Velocity Monitoring

Team velocity was recorded using the completed story points for each sprint.

| Sprint | Completed story points |
|---|---:|
| Sprint 1 | 34 |
| Sprint 2 | 35 |
| Sprint 3 | 40 |
| **Total** | **109** |
| **Average velocity** | **36.33 story points per sprint** |

**Evidence locations:**

- `docs/measurement/velocity/Team_Velocity_Evidence.md`
- `docs/measurement/velocity/Team_Velocity_Chart.png`

The three-sprint comparison provides a record of completed story points. It does not imply that historical daily progress data was available for every sprint.

## 6. Estimation and Performance Monitoring

The team maintained estimation and performance evidence through the following assigned activities:

| Team member | Monitoring or estimation evidence | Evidence location |
|---|---|---|
| Shashank | PERT calculations and COCOMO I | `sprint2/shashank/pert/` and `sprint2/shashank/cocomo/` |
| Vaishnavi | PERT network diagram and critical path | `sprint2/vaishnavi/pert/` |
| Kalyan | EVM and COCOMO II | `sprint2/kalyan/` and relevant Sprint 3 measurement evidence |
| Chethan | Sprint burndown and team velocity | `sprint3/burndown/` and `docs/measurement/velocity/` |

The detailed calculations and assumptions are maintained in the corresponding evidence files and are not replaced by this summary.

## 7. Implementation and Testing Progress

All three sprints' assigned implementation and testing work was completed. Individual test evidence remains separate from shared team testing evidence.

The team-level testing record is maintained in:

- `team_testing/FINAL_TESTING_EVIDENCE.md`
- `team_testing/results/`
- `team_testing/white_box/`
- `team_testing/symbolic_execution/`
- `team_testing/concolic_testing/`

The integrated application is maintained at `src/main.py`.

The integrated application regression record reports 416 tests passed with no failures or errors at repository commit `bb3add1` on 15 December 2026. This is a historical regression run and must not be described as a test run at the later commit `c4b8536`.

Shashank's subsequent Sprint 3 test execution is recorded separately as 11/11 passed in his individual Sprint 3 evidence. It is not added to the earlier 416-test execution as though both were one test run.

Individual implementation and testing records are retained in the respective member folders:

- `sprint1/`
- `sprint2/`
- `sprint3/`

The team testing summary does not combine individual test totals with shared team test results.

## 8. Repository and Change Monitoring

Project changes and integration progress were monitored through repository commits, branches and pull requests.

Relevant integration and completion records include:

- PR #80 – Sprint 3 review and retrospective.
- PR #81 – shared application and defect fixes.
- PR #82 – Chethan's Sprint 3 implementation.
- PR #85 – Shashank's Sprint 3 implementation.
- PR #86 – updates to PERT and COCOMO I evidence.

The latest recorded repository update relevant to this review is commit `c4b8536`, which organised Shashank's Sprint 3 evidence and updated the team regression record.

The integrated application path is `src/main.py`.

## 9. Monitoring Limitations and Evidence Qualifications

The following limitations are recorded to maintain accuracy and traceability:

1. Historical daily actual burndown values were not retained for Sprint 1 and Sprint 2.
2. Sprint 3 burndown evidence records the initial and final checkpoints; intermediate daily actual values were not retained.
3. The integrated 416-test regression execution relates to commit `bb3add1` on 15 December 2026. It is not evidence of a new 416-test run at commit `c4b8536`.
4. Shashank's 11/11 Sprint 3 test execution is a separate individual test record.
5. Individual test results and shared team test results are maintained separately and must not be added together as one test execution.
6. Estimation and measurement results should be interpreted using the assumptions and limitations recorded in their respective evidence files.

No missing historical daily burndown values have been fabricated or reconstructed.

## 10. Review Outcome

The available evidence records the team's planned scope, completion of all 40 user stories and 109 story points, sprint-level progress, three-sprint velocity, assigned monitoring and estimation contributions, implementation and testing status, and repository integration history.

The monitoring evidence includes contributions from all four team members while preserving the distinction between team-level records and individual evidence.

**Review status:** Team monitoring evidence updated and reviewed on 18 December 2026.