# Final CMMI Level 2 Internal Audit Report

## 1. Project Information

| Item | Details |
|---|---|
| Project | Software Bug Tracking and Reporting Tool |
| Module | CO7095 – Software Measurement and Quality Assurance |
| Review date | 18 December 2026 |
| Review type | Internal academic CMMI Level 2 process and evidence review |
| Team size | Four members |
| Development sprints | Three |
| Total user stories | 40 |
| Total story points | 109 |
| Review status | Completed |

## 2. Audit Purpose

The purpose of this review was to assess the completeness and consistency of the team's CMMI Level 2 process documentation and supporting project evidence.

The review examined the six documented process areas, their supporting records, corrective actions and the evidence produced during the three development sprints.

The review was conducted as an internal academic assessment of project practices. It was not a formal CMMI appraisal, certification or independent external audit.

## 3. Audit Scope

The review covered the following six CMMI Level 2 process areas:

| Process Area | Abbreviation | Evidence Location |
|---|---|---|
| Requirements Management | REQM | `01_requirements_management/` |
| Project Planning | PP | `03_project_planning/` |
| Project Monitoring and Control | PMC | `02_project_monitoring_and_control/` |
| Configuration Management | CM | `04_configuration_management/` |
| Measurement and Analysis | MA | `05_measurement_and_analysis/` |
| Process and Product Quality Assurance | PPQA | `06_process_and_product_quality_assurance/` |

The review considered:

- Requirements identification, allocation and traceability.
- Project and sprint planning.
- Sprint progress and completion monitoring.
- Repository configuration and change records.
- Project measurements and estimation calculations.
- Quality assurance, testing and corrective actions.
- Consistency between process documentation and supporting evidence.

## 4. Project Completion Summary

The project contained 40 user stories and 109 planned story points across three sprints.

| Sprint | User Stories | Planned Story Points | Completed Story Points |
|---|---:|---:|---:|
| Sprint 1 | 14 | 34 | 34 |
| Sprint 2 | 13 | 35 | 35 |
| Sprint 3 | 13 | 40 | 40 |
| **Total** | **40** | **109** | **109** |

All planned user stories and story points were completed.

Sprint 3 completion was confirmed on 18 December 2026. Its official sprint end date was 3 January 2027.

## 5. Team Responsibilities and Evidence Ownership

| Team member | Responsibilities |
|---|---|
| Chethan | Assigned implementation and testing; CMMI audit documentation, team burndown and velocity evidence |
| Shashank | Assigned implementation and testing; PERT calculations and COCOMO I estimation |
| Vaishnavi | Assigned implementation and testing; PERT network diagram and critical-path evidence |
| Kalyan | Assigned implementation and testing; EVM and COCOMO II estimation |

Individual implementation and testing evidence remains in each member's sprint folders.

Shared team-level testing and process evidence remains in the relevant team evidence locations, including `team_testing/`.

The review preserves this distinction and does not treat individual test results as shared team execution totals.

## 6. Process Area Review Results

### 6.1 Requirements Management (REQM)

**Evidence reviewed:** `01_requirements_management/requirements_management.md`

The requirements management documentation records the project requirements baseline, sprint allocations and requirements management activities.

The final project baseline contains 40 user stories and 109 story points. Requirements were allocated across the four team members and three development sprints.

The review found that the requirements documentation had been updated to reflect the completed project allocation and available implementation and testing traceability evidence.

**Review outcome:** Documentation reviewed and updated.

### 6.2 Project Planning (PP)

**Evidence reviewed:**
- `03_project_planning/project_planning.md`
- `03_project_planning/planning_evidence.md`

The planning documentation records project and sprint planning activities, responsibilities, estimates and supporting planning evidence.

The review considered the sprint baselines, team allocations and available estimation records, including PERT and COCOMO calculations.

Shashank's updated PERT evidence records the critical path as A-B-D-E-F-G, with an estimated duration of 17.51 working days. The alternative path through C is estimated at 17.34 working days, giving 0.17 days of float.

The COCOMO I evidence records a source-size estimate of 3.224 KSLOC, effort of 8.20 person-months, development time of 5.56 months and estimated staffing of 1.47.

The source-size evidence includes duplicated shared and individual implementation modules and is not a measure of unique application code.

**Review outcome:** Documentation reviewed and updated; estimation assumptions and limitations retained.

### 6.3 Project Monitoring and Control (PMC)

**Evidence reviewed:**
- `02_project_monitoring_and_control/project_monitoring_and_control.md`
- `02_project_monitoring_and_control/monitoring_evidence.md`
- Sprint burndown and velocity evidence.

The monitoring documentation records sprint progress, completion and available project monitoring measurements.

The final sprint results are:

| Sprint | Planned Points | Completed Points |
|---|---:|---:|
| Sprint 1 | 34 | 34 |
| Sprint 2 | 35 | 35 |
| Sprint 3 | 40 | 40 |
| **Total** | **109** | **109** |

Recorded sprint velocities were 34, 35 and 40 story points, giving an average of 36.33 story points.

Historical daily actual burndown values were not retained for every sprint. The documentation records the available evidence without inventing missing daily values.

**Review outcome:** Documentation reviewed and updated; historical measurement limitation explicitly recorded.

### 6.4 Configuration Management (CM)

**Evidence reviewed:**
- `04_configuration_management/configuration_management.md`
- `04_configuration_management/configuration_evidence.md`
- Repository branches, commits and pull-request records.

The configuration management documentation records the team's repository and change-management practices.

The review considered the available Git history, branches, pull requests and integration records.

The reviewed evidence includes the integration and implementation changes associated with the project sprints and the relevant merged pull requests.

**Review outcome:** Documentation reviewed and updated using available repository evidence.

### 6.5 Measurement and Analysis (MA)

**Evidence reviewed:** `05_measurement_and_analysis/measurement_and_analysis.md`

The measurement documentation consolidates available project measurements and estimation evidence.

It includes:

- Sprint story-point completion and velocity.
- Available burndown evidence.
- PERT calculations.
- COCOMO I and COCOMO II estimates.
- EVM calculations and their assumptions.
- Testing and coverage measurements.
- Measurement limitations and interpretation.

The available EVM evidence distinguishes historical team measurements from individual retrospective calculations. Retrospective estimated actual-cost figures are not represented as timesheet-confirmed expenditure.

**Review outcome:** Documentation reviewed and updated; measurement assumptions and limitations explicitly recorded.

### 6.6 Process and Product Quality Assurance (PPQA)

**Evidence reviewed:** `06_process_and_product_quality_assurance/PPQA_AUDIT_AND_FINDINGS.md`

The PPQA documentation records the internal review findings, corrective actions, evidence limitations and final review checklist.

The documentation index was updated to describe the six process areas and the completed project evidence structure.

The corrective-action register records the reviewed corrections and the historical burndown limitation.

**Review outcome:** Findings and corrective-action documentation updated and reviewed.

## 7. Testing and Quality Assurance Summary

### 7.1 Shared team testing

Shared team testing evidence is maintained in `team_testing/`.

It includes:

- Black-box testing.
- White-box testing and coverage.
- Symbolic execution.
- Concolic testing.
- Shared test execution records.

The integrated application regression record reports:

| Measure | Result |
|---|---:|
| Tests passed | 416 |
| Failures | 0 |
| Errors | 0 |
| Execution date | 15 December 2026 |
| Repository commit | `bb3add1` |

The shared white-box testing evidence records 94% coverage, with 743 statements, 34 missed statements, 306 branches and 34 partial branches.

Symbolic and concolic testing results are documented according to their actual scope. They are not presented as complete application-wide symbolic or concolic verification.

### 7.2 Individual testing

Individual test evidence remains in the respective team members' sprint folders.

The review considered the available individual testing records separately from the shared team testing results.

Shashank's Sprint 3 test execution separately reports 11 tests passed. This was recorded after the integrated 416-test regression run and is not included in that run's total.

Individual and shared test totals must not be combined as though they were one execution.

### 7.3 Testing review outcome

The available test records demonstrate that testing was performed at individual and shared team levels, with execution results and coverage measurements documented.

The review does not claim that every testing technique exhaustively verified every application behaviour.

**Review outcome:** Available testing evidence reviewed; execution scope and limitations retained.

## 8. Corrective Actions and Findings

The findings and corrective actions are maintained in:

`06_process_and_product_quality_assurance/PPQA_AUDIT_AND_FINDINGS.md`

The final corrective-action position is summarised below.

| Finding | Area | Final position |
|---|---|---|
| RM-01 | Requirements Management | Correction completed and reviewed |
| PLN-01 | Project Planning | Correction completed and reviewed |
| PMC-01 | Project Monitoring and Control | Correction completed and reviewed |
| PMC-02 | Project Monitoring and Control | Historical daily burndown limitation documented |
| CM-01 | Configuration Management | Correction completed and reviewed |
| MA-01 | Measurement and Analysis | Correction completed and reviewed |
| DOC-01 | Documentation index | README correction completed and reviewed |

The corrective-action register also records the related actions and supporting evidence.

The historical burndown limitation remains documented as a limitation and future improvement area rather than being represented as a completed reconstruction.

## 9. Evidence Limitations and Audit Qualifications

The following qualifications apply to the reviewed evidence:

1. Historical daily actual burndown values were not retained for every sprint. Missing values have not been invented.
2. Sprint 3 completion was confirmed on 18 December 2026, before its official end date of 3 January 2027.
3. COCOMO I source-size evidence includes duplicated shared and individual implementation modules.
4. Retrospective EVM actual-cost figures are estimates, not timesheet-confirmed expenditure.
5. Historical team EVM evidence is limited to available Sprint 1 and Sprint 2 records. Individual EVM calculations remain separately identified.
6. The integrated 416-test regression run predates Shashank's separate Sprint 3 test execution.
7. Individual and team testing evidence is kept separate to avoid double-counting.
8. Symbolic and concolic testing results are reported within their documented scope.
9. This review is an internal academic evidence review, not a formal CMMI appraisal or independent external audit.

These qualifications are retained to ensure that the final report accurately reflects the evidence available.

## 10. Overall Audit Conclusion

The internal review of the team's six CMMI Level 2 process-area documentation sets and their available supporting evidence has been completed.

The reviewed project records show that:

- All 40 planned user stories were completed.
- All 109 planned story points were completed.
- Project planning and sprint monitoring evidence was updated.
- Repository configuration and change records were documented.
- Measurement and estimation evidence was consolidated with its assumptions.
- Individual and shared team testing evidence was distinguished.
- PPQA findings and corrective actions were documented.
- Known historical evidence limitations were retained transparently.

The process-area documents and supporting evidence provide a consolidated record of the team's project practices across the three development sprints.

**Final review status:** Internal CMMI Level 2 documentation and evidence review completed on 18 December 2026.
