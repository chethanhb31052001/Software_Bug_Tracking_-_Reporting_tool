# Requirements Management (REQM)

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Requirements Management (REQM)  
**Review date:** 18 December 2026

## 1. Purpose

This document describes the requirements management practices followed by the four-member team during development of the Software Bug Tracking and Reporting Tool.

The purpose is to establish and maintain an agreed understanding of project requirements, allocate ownership, manage changes and maintain traceability between requirements, implementation and testing evidence.

The process supports the CMMI-DEV v1.3 Requirements Management process area. This documentation is an internal academic project record and does not claim formal CMMI certification or appraisal.

## 2. Requirements Identification

The project requirements are documented in the repository's `USER_REQUIREMENTS.md` file.

The requirements baseline contains:

- 40 identified user requirements.
- Requirement identifiers UR01–UR40.
- Three development sprints.
- Four team members.
- Defined story ownership and sprint allocations.
- Associated descriptions and acceptance criteria.

The requirements are used as the basis for sprint planning, implementation, testing and project monitoring.

## 3. Requirements Baseline

The approved project baseline is:

| Sprint | Requirements / User Stories | Planned Story Points | Completion |
|---|---:|---:|---|
| Sprint 1 | 14 | 34 | Completed |
| Sprint 2 | 13 | 35 | Completed |
| Sprint 3 | 13 | 40 | Completed |
| **Total** | **40** | **109** | **Completed** |

The baseline is maintained in `USER_REQUIREMENTS.md` and supported by sprint planning and project monitoring records.

Changes to requirements or scope must be recorded rather than silently changing the agreed baseline.

## 4. Requirements Ownership and Sprint Allocation

Requirements were allocated across the four team members.

### 4.1 Sprint 1

| Team member | Assigned requirements |
|---|---|
| Chethan | UR01, UR04, UR05 |
| Shashank | UR02, UR08, UR11 |
| Vaishnavi | UR03, UR07, UR12 |
| Kalyan | UR14, UR18, UR20, UR21, UR22 |

### 4.2 Sprint 2

| Team member | Assigned requirements |
|---|---|
| Chethan | UR06, UR09, UR10 |
| Shashank | UR15, UR16, UR19 |
| Vaishnavi | UR17, UR33, UR35 |
| Kalyan | UR23, UR24, UR25, UR26 |

### 4.3 Sprint 3

| Team member | Assigned requirements |
|---|---|
| Chethan | UR13, UR32, UR37 |
| Shashank | UR31, UR34, UR40 |
| Vaishnavi | UR36, UR38, UR39 |
| Kalyan | UR27, UR28, UR29, UR30 |

Each member is responsible for providing implementation and testing evidence for their assigned requirements.

Individual contributions are maintained in the respective member's sprint evidence. Shared application and team-level evidence are maintained separately.

## 5. Requirements Tracking

Requirements progress was monitored using the team's project tracking records, sprint allocations, GitHub Issues, implementation branches, pull requests and testing evidence.

The team used the following practices:

- Allocate requirements to a responsible team member.
- Associate requirements with the planned sprint.
- Track implementation through assigned work and repository changes.
- Review changes through pull requests.
- Check functionality against the relevant acceptance criteria.
- Maintain associated testing and execution evidence.
- Record defects and corrective changes where identified.

All 40 planned user stories were completed across the three sprints, representing 109 completed story points.

Completion of a user story does not automatically imply that every possible behaviour has been independently verified. Testing claims must be supported by the corresponding test records.

## 6. Requirements Change Management

Requirements and related implementation changes are controlled through the project's Git and GitHub workflow.

The team uses:

- GitHub Issues to record and track assigned work.
- Development branches to isolate changes.
- Git commits to maintain change history.
- Pull requests to propose and review changes.
- Integration and regression testing to check changes against existing functionality.

Changes affecting requirements, acceptance criteria or implementation must be reflected in the relevant project records.

The repository history and pull requests provide supporting evidence of changes made during development.

## 7. Requirements Traceability

Requirements traceability connects each requirement to its assigned owner, implementation evidence and relevant testing evidence.

The main traceability sources are:

| Traceability item | Evidence location |
|---|---|
| Requirement identifier and description | `USER_REQUIREMENTS.md` |
| Sprint and member allocation | `USER_REQUIREMENTS.md` and sprint planning records |
| Shared application implementation | `src/main.py` |
| Individual implementation | Relevant member and sprint implementation folders |
| Individual testing | Relevant member and sprint testing evidence |
| Shared team testing | `team_testing/` |
| Integration and regression testing | Sprint integration and regression evidence |
| Change history | Git commits and GitHub pull requests |

The implementation and test evidence must be interpreted according to its actual scope. Shared application tests and individual member tests are separate evidence sources.

The implementation and testing traceability records identify the relevant team member, implementation code path, test file and corresponding test functions for the features covered by the available evidence. Traceability claims are limited to identifiable implementation and test records.

## 8. Implementation and Testing Evidence Review

The project implementation is maintained in the GitHub repository.

The integrated application is located at:

`src/main.py`

Individual implementation work is also retained in the respective sprint and member evidence folders.

The review distinguishes shared application functionality from individual implementation modules and does not attribute one member's work to another.

### 8.1 Integrated application evidence

The integrated application regression record reports:

| Measure | Result |
|---|---:|
| Tests passed | 416 |
| Failures | 0 |
| Errors | 0 |
| Repository commit | `bb3add1` |
| Execution date | 15 December 2026 |

This result represents the recorded integrated regression execution. It does not include later individual test executions.

### 8.2 Individual implementation and testing evidence

Each team member's implementation and testing records remain in their own sprint folders.

The review considers the evidence according to the assigned requirements and the corresponding implementation and test records.

Shashank's Sprint 3 testing record separately reports 11 tests passed. This execution occurred after the integrated 416-test regression run and is not added to that run's total.

### 8.3 Testing evidence principles

The following distinctions are maintained:

- Individual testing results are not presented as shared team test totals.
- Shared team testing results are not attributed to one individual.
- Test execution totals are reported with their execution date and repository state.
- Coverage figures are associated with the relevant test run.
- Symbolic and concolic testing results are reported according to their documented scope.
- Requirements without directly identifiable acceptance or test evidence must not be described as independently verified.

## 9. Requirements Review and Evidence Limitations

The requirements review identified and corrected outdated statements in the earlier documentation.

The following principles apply to the final requirements record:

1. The integrated application is maintained in the project repository at `src/main.py`.
2. The project has completed all 40 planned user stories and 109 planned story points.
3. Implementation evidence includes both the shared application and individual member contributions.
4. Individual and shared team testing records remain separate.
5. The integrated 416-test regression result is retained as its own historical execution record.
6. Shashank's later Sprint 3 test execution is recorded separately.
7. A completed story is not automatically described as having every acceptance criterion independently verified.
8. Requirement-to-code and requirement-to-test traceability is supported by identifiable implementation and test records.

Historical test results are not replaced by later executions. Each result remains associated with its original execution context.

## 10. Supporting Evidence

The following project records support Requirements Management:

- `USER_REQUIREMENTS.md`
- `docs/cmmi_level_2/01_requirements_management/requirements_management.md`
- `docs/cmmi_level_2/03_project_planning/project_planning.md`
- `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- `src/main.py`
- Individual sprint implementation and testing evidence.
- `team_testing/`
- Sprint integration and regression evidence.
- GitHub Issues, branches, commits and pull requests.

These records provide evidence of requirements identification, ownership, allocation, implementation, testing and change tracking.

## 11. REQM Conclusion

The project established a requirements baseline of 40 user stories and 109 story points, allocated across four team members and three development sprints.

All planned user stories and story points were completed. Requirements were tracked through sprint allocation, GitHub work records, implementation changes, pull requests and testing evidence.

The updated documentation distinguishes individual contributions from shared team evidence and records the actual integrated regression result separately from later individual testing executions.

Requirements Management documentation has been updated to reflect the completed project and the available evidence.