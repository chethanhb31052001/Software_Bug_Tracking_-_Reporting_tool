# Process and Product Quality Assurance (PPQA) – Audit and Findings

## 1. Project Information

| Item | Details |
|---|---|
| Project | Software Bug Tracking and Reporting Tool |
| Module | CO7095 – Software Measurement and Quality Assurance |
| Review date | 18 December 2026 |
| Review scope | CMMI Level 2 process documentation and supporting project evidence |
| Team size | Four members |
| Project baseline | 40 user stories and 109 story points |
| Review type | Internal academic process and evidence review |

## 2. Purpose

This document records the internal review of the team's CMMI Level 2 process documentation and supporting evidence.

The review considers whether the documented processes, project records and corrective actions are consistent with the work completed across the three development sprints.

This is an internal academic evidence review. It is not a formal CMMI appraisal, certification or independent external audit.

## 3. Review Scope

The review covers the six CMMI Level 2 process areas documented in this project:

1. Requirements Management (REQM)
2. Project Planning (PP)
3. Project Monitoring and Control (PMC)
4. Configuration Management (CM)
5. Measurement and Analysis (MA)
6. Process and Product Quality Assurance (PPQA)

The review also considers:

- Requirements and implementation/test traceability.
- Sprint plans, allocations and completion records.
- Repository branches, commits and pull requests.
- Individual and team testing evidence.
- Measurement and estimation records.
- Document consistency and corrective-action records.

## 4. Project Baseline Reviewed

| Sprint | User Stories | Story Points | Completion |
|---|---:|---:|---|
| Sprint 1 | 14 | 34 | Completed |
| Sprint 2 | 13 | 35 | Completed |
| Sprint 3 | 13 | 40 | Completed |
| **Total** | **40** | **109** | **Completed** |

Sprint 3 completion was confirmed on 18 December 2026. Its official sprint end date was 3 January 2027.

## 5. Team Responsibilities

| Team member | Main responsibilities and evidence |
|---|---|
| Chethan | Assigned implementation and testing; CMMI audit documentation, team burndown and velocity evidence |
| Shashank | Assigned implementation and testing; PERT calculations and COCOMO I estimation |
| Vaishnavi | Assigned implementation and testing; PERT network diagram and critical-path evidence |
| Kalyan | Assigned implementation and testing; EVM and COCOMO II estimation |

Individual implementation and testing evidence remains in the respective members' sprint folders. Shared team testing evidence remains in `team_testing/`.

## 6. Audit Findings

| Finding ID | Process area | Finding / review observation | Status |
|---|---|---|---|
| RM-01 | Requirements Management | Requirements documentation and sprint allocations were reviewed and reconciled with the completed project baseline. | Correction completed and reviewed |
| PLN-01 | Project Planning | Sprint planning and estimation documentation was updated to reflect the completed project work and available estimation evidence. | Correction completed and reviewed |
| PMC-01 | Project Monitoring and Control | Sprint monitoring and completion evidence was updated to include Sprint 3 and the final three-sprint project position. | Correction completed and reviewed |
| PMC-02 | Project Monitoring and Control | Historical daily actual burndown values were not retained for all sprints. Available records are used without inventing missing daily measurements. | Limitation documented |
| CM-01 | Configuration Management | Repository configuration, branch, commit and pull-request evidence was reviewed and documented. | Correction completed and reviewed |
| MA-01 | Measurement and Analysis | Measurement documentation was updated to include the completed three-sprint results and available estimation, velocity and testing measurements. | Correction completed and reviewed |
| DOC-01 | Documentation index | The CMMI README was updated to reflect all six process areas, the completed three-sprint baseline and the actual evidence structure. | Correction completed and reviewed |

## 7. Corrective Action Register

| Action ID | Related finding | Corrective action / evidence | Status |
|---|---|---|---|
| CA-01 | RM-01 | Updated requirements management documentation and reviewed requirements allocation and traceability evidence. | Completed and reviewed |
| CA-02 | PLN-01 | Updated project planning documentation and incorporated the available planning and estimation evidence. | Completed and reviewed |
| CA-03 | PMC-01 | Updated monitoring documentation with the final Sprint 3 and three-sprint completion position. | Completed and reviewed |
| CA-04 | PMC-02 | Recorded the limitation concerning unavailable historical daily burndown actuals. No missing values were fabricated. | Limitation documented; future improvement |
| CA-05 | CM-01 | Updated configuration management documentation using the available repository and change-control records. | Completed and reviewed |
| CA-06 | MA-01 | Updated measurement and analysis documentation with the available final project measurements and their limitations. | Completed and reviewed |
| CA-07 | DOC-01 | Revised the CMMI README to describe the six process areas, completed project baseline and evidence structure. | Correction completed and reviewed |

## 8. Testing and Quality Evidence Reviewed

The review considered the available individual and shared testing records.

### 8.1 Shared team testing evidence

Shared team-level testing evidence is maintained in `team_testing/`, including:

- Team black-box testing results.
- Team white-box testing and coverage results.
- Team symbolic execution evidence.
- Team concolic testing evidence.
- Shared testing records and execution outputs.

The integrated application regression record reports **416 tests passed with zero failures or errors**, executed against repository commit `bb3add1` on 15 December 2026.

### 8.2 Individual testing evidence

Each member's individual testing evidence remains in their respective sprint folders. These records are not combined with the shared team testing totals.

Shashank's Sprint 3 testing record separately reports 11 tests passed. This execution occurred after the 416-test integrated regression run and must not be represented as part of that same run.

### 8.3 Coverage and testing limitations

Testing techniques and results are reported according to their actual evidence. Partial symbolic execution results and targeted concolic testing results are not presented as complete application-wide verification.

Individual and team testing totals are kept separate to avoid double-counting.

## 9. Measurement and Evidence Limitations

The following limitations were retained in the project records:

1. Historical daily actual burndown values were not available for every sprint. Missing daily values have not been reconstructed or invented.
2. Sprint 3 completion is supported by the available completion evidence; the official sprint end date remained 3 January 2027.
3. COCOMO I source-size evidence includes duplicated shared and individual implementation modules and is not presented as a count of unique application code.
4. EVM actual-cost figures based on retrospective estimates are identified as estimates, not timesheet-confirmed actual expenditure.
5. Historical team EVM evidence is limited to the available Sprint 1 and Sprint 2 records; individual EVM calculations are identified separately.
6. The 416-test integrated regression run predates Shashank's separate Sprint 3 test execution.
7. The project review is an internal academic evidence review, not an independent external CMMI appraisal.

These limitations do not justify inventing or changing historical records. They remain visible so that the evidence can be interpreted accurately.

## 10. Final Review Checklist

- [x] Requirements Management documentation reviewed.
- [x] Project Planning documentation reviewed.
- [x] Project Monitoring and Control documentation reviewed.
- [x] Configuration Management documentation reviewed.
- [x] Measurement and Analysis documentation reviewed.
- [x] PPQA findings and corrective actions updated.
- [x] Three-sprint baseline reconciled to 40 user stories and 109 story points.
- [x] Sprint 3 completion and team-member evidence incorporated.
- [x] Available team and individual testing evidence distinguished.
- [x] Historical measurement and testing limitations documented.
- [x] CMMI README final consistency review completed.
- [x] Final consolidated CMMI Level 2 audit document prepared.

## 11. Review Conclusion

The internal review of the six CMMI Level 2 process-area documentation sets and their available supporting evidence has been completed.

The project records show completion of all 40 planned user stories and 109 story points across three sprints. The process documentation, project measurements, repository records, testing evidence and corrective-action records have been updated to reflect the available evidence.

Known evidence limitations have been explicitly documented rather than concealed or replaced with unsupported values. Individual contributions and testing results remain separate from shared team-level evidence.
