# CMMI Level 2 – Project Planning (PP)

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Project Planning (PP)  
**Review date:** 18 December 2026

## 1. Purpose

This document describes how the Software Bug Tracking and Reporting Tool project was planned, organised, estimated and reviewed.

Project Planning establishes and maintains the project plan, including:

- Project scope and objectives.
- Work breakdown and activities.
- Requirements and sprint allocation.
- Effort and schedule estimates.
- Team responsibilities and resources.
- Project risks and mitigation.
- Stakeholder involvement and commitments.
- Monitoring and revision of the project plan.

The project plan is maintained using the agreed project baseline and supporting records.

## 2. Project Overview

**Project Name:** Software Bug Tracking and Reporting Tool

**Module:** CO7095

**Development Language:** Python

**Development Environment:** PyCharm

**Version Control and Project Management:** Git and GitHub

The project aims to develop a software bug tracking application that allows users to manage projects and software bugs, maintain bug information, track status changes and access relevant reports.

The detailed functional requirements are maintained in `USER_REQUIREMENTS.md`, covering 40 user stories identified as UR01–UR40.

## 3. Project Scope

The planned project functionality includes:

- User registration and authentication.
- User profile management.
- Project creation and management.
- Project membership and access control.
- Bug reporting and bug detail management.
- Bug severity and priority management.
- Bug status updates and status history.
- Bug assignment and comments.
- Bug searching and filtering.
- Bug summaries and report generation.
- Input validation and security controls.

The detailed scope is defined by the user stories and their acceptance criteria.

Any proposed scope changes must be reviewed through the Requirements Management process. Approved changes must be reflected in the affected planning, implementation, testing and measurement records.

## 4. Project Team and Responsibilities

The project was undertaken by four team members.

| Team member | Development and planning responsibilities |
|---|---|
| Chethan | Assigned user-story implementation and individual testing; CMMI documentation and audit coordination; sprint burndown charts; team velocity evidence. |
| Shashank | Assigned user-story implementation and individual testing; PERT time calculations; COCOMO I estimation. |
| Vaishnavi | Assigned user-story implementation and individual testing; PERT network diagram; critical path analysis. |
| Kalyan | Assigned user-story implementation and individual testing; Earned Value Management (EVM); COCOMO II estimation. |

Each member is responsible for the work allocated to them and for maintaining supporting implementation, testing and relevant planning evidence.

Individual contributions are documented in the respective member and sprint folders. Shared project planning and monitoring records are maintained in the common project documentation.

## 5. Work Breakdown and Sprint Planning

The project was organised into three sprints.

### 5.1 Sprint 1 – Requirements and Initial Development

**Period:** 2 November – 23 November 2026

Planned activities included:

- Project selection and scope confirmation.
- Reviewing the coursework brief and assessment requirements.
- Preparing functional and non-functional requirements.
- Creating user stories and acceptance criteria.
- Planning Poker and story-point estimation.
- Establishing the GitHub repository and Scrum board.
- Preparing the initial CMMI documentation structure.
- Beginning allocated implementation and testing work.

The Sprint 1 baseline was 14 user stories and 34 story points.

The sprint was completed against the recorded baseline. Subsequent evidence uploads and pull request merges are distinguished from the actual completion dates of the underlying work.

### 5.2 Sprint 2 – Development and Project Management

**Period:** 24 November – 14 December 2026

Planned activities included:

- Implementing assigned user stories.
- Testing implemented functionality.
- Preparing Project Planning, Project Monitoring and Control, and Configuration Management documentation.
- Preparing PERT and critical path calculations.
- Performing COCOMO I and COCOMO II estimation.
- Preparing Earned Value Management evidence.
- Producing sprint burndown and team velocity records.
- Consolidating testing and coverage evidence.

Sprint 2 had a baseline of 13 user stories and 35 story points.

The recorded evidence indicates that assigned implementation and testing work was completed by 10 December. The official sprint period ended on 14 December.

### 5.3 Sprint 3 – Final Development and Verification

**Official period:** 15 December 2026 – 3 January 2027

Sprint 3 covered the remaining 13 user stories and 40 planned story points.

Planned activities included:

- Completing remaining allocated implementation.
- Executing individual and shared tests.
- Reviewing requirements traceability.
- Completing symbolic execution and concolic testing evidence where required.
- Reviewing test coverage and test results.
- Completing CMMI documentation updates and review.
- Preparing and reviewing the final report and demonstration.

The assigned Sprint 3 implementation and testing work was completed by 18 December 2026. The official sprint end date remains 3 January 2027.

## 6. User Story Allocation

The project contains 40 user stories allocated across three sprints.

| Team member | Sprint 1 | Sprint 2 | Sprint 3 | Total |
|---|---|---|---|---:|
| Chethan | UR01, UR04, UR05 | UR06, UR09, UR10 | UR13, UR32, UR37 | 9 |
| Shashank | UR02, UR08, UR11 | UR15, UR16, UR19 | UR31, UR34, UR40 | 9 |
| Vaishnavi | UR03, UR07, UR12 | UR17, UR33, UR35 | UR36, UR38, UR39 | 9 |
| Kalyan | UR14, UR18, UR20, UR21, UR22 | UR23, UR24, UR25, UR26 | UR27, UR28, UR29, UR30 | 13 |
| **Total** | **14** | **13** | **13** | **40** |

The allocation is documented in `USER_REQUIREMENTS.md`.

The team reviews workload distribution using both the number of assigned stories and their estimated complexity. Story count alone is not sufficient to determine workload because different stories can require different levels of effort.

The allocation identifies responsibility but does not independently establish implementation completion or acceptance.

## 7. Estimation and Planning Poker

The team used Planning Poker to estimate the relative effort and complexity of the 40 user stories.

The recorded estimation scale is:

| Story points | Estimation meaning |
|---|---|
| 1 | Very simple task |
| 2 | Simple task |
| 3 | Moderate task |
| 4 | Complex or highly important task |

The agreed sprint estimates are:

| Sprint | User stories | Planned story points |
|---|---:|---:|
| Sprint 1 | 14 | 34 |
| Sprint 2 | 13 | 35 |
| Sprint 3 | 13 | 40 |
| **Total** | **40** | **109** |

These estimates were used for sprint planning, workload assessment and progress measurement.

The team maintained additional estimation records through assigned activities:

- Shashank prepared PERT calculations and COCOMO I estimates.
- Vaishnavi prepared the PERT network diagram and critical path analysis.
- Kalyan prepared EVM and COCOMO II evidence.
- Chethan maintained sprint burndown and team velocity evidence.

Detailed calculations and assumptions are retained in the relevant evidence files. The project-wide story-point baseline remains the agreed 109 points.

## 8. Project Resources

The project used the following resources:

| Resource | Purpose |
|---|---|
| Python | Application development |
| PyCharm | Development environment |
| Git and GitHub | Source control and collaboration |
| GitHub repository | Source code and documentation |
| GitHub Issues | Task and requirement tracking |
| GitHub Projects | Sprint planning and progress monitoring |
| GitHub branches and pull requests | Code collaboration and review |
| Python unittest | Test execution and verification |
| Coverage.py | Statement and branch coverage measurement where applicable |
| Microsoft Teams | Team communication and coordination |

Resource planning included allocating development, testing and documentation responsibilities across the four team members.

Resource constraints and workload imbalances were reviewed during sprint planning and project reviews.

## 9. Project Risks and Mitigation

The team identified and monitored risks that could affect project delivery.

| Identified risk | Potential impact | Mitigation approach |
|---|---|---|
| Uneven workload distribution | Delays or unequal contribution | Review story allocation and workload regularly |
| Incomplete requirements understanding | Incorrect implementation | Refer to acceptance criteria and discuss unclear requirements |
| Delayed implementation | Sprint objectives may not be achieved | Monitor GitHub issues and review progress |
| Insufficient testing | Defects may remain undetected | Prepare and execute tests for allocated stories |
| Missing project evidence | Reduced assessment quality | Maintain supporting evidence and link it to relevant work |
| Integration problems | Application components may not work together | Integrate changes through repository branches and pull requests |
| Inconsistent estimates | Unreliable planning and measurement | Review assumptions and reconcile estimation records |
| Incomplete documentation | CMMI and report requirements may not be satisfied | Maintain and review documentation throughout the project |

Risk mitigation actions were considered during sprint planning, implementation reviews and project documentation reviews.

## 10. Stakeholder Involvement and Planning Commitments

Project planning required coordination between the four team members and alignment with the coursework requirements.

The team used:

- Team discussions to agree project scope and responsibilities.
- Planning Poker and sprint planning to establish estimates and work allocation.
- GitHub issues and the Scrum board to communicate assigned work and status.
- Pull requests to review and integrate implementation changes.
- Testing and project review records to assess completed work.
- Team communication to identify risks, constraints and required corrective actions.

Team members were responsible for their allocated activities and for communicating delays, blockers or changes that could affect the agreed plan.

Planning decisions and significant changes were recorded in the relevant project documentation or GitHub records.

## 11. Project Plan Monitoring and Maintenance

The project plan was monitored using:

- GitHub issue status.
- Sprint milestones and deadlines.
- GitHub Projects Scrum board.
- Pull requests and commit history.
- Sprint burndown charts.
- Team velocity calculations.
- Test execution and coverage results.
- Team review and planning records.

Progress was compared against the agreed project baseline.

When actual progress, estimates or project scope differed from the plan, the team used the following approach:

1. Identify and record the deviation.
2. Assess its impact on scope, schedule, effort, resources and testing.
3. Discuss the impact with the relevant team members.
4. Agree any necessary corrective action or plan change.
5. Update affected planning and tracking records.
6. Retain evidence of the decision and resulting action.

Historical planning records were retained rather than overwritten in a way that would hide earlier estimates or actual results.

## 12. Supporting Evidence

The following records support Project Planning:

- `USER_REQUIREMENTS.md`.
- `docs/cmmi_level_2/01_requirements_management/requirements_management.md`.
- `docs/cmmi_level_2/03_project_planning/planning_evidence.md`.
- Sprint planning and user-story allocation records.
- Planning Poker evidence.
- GitHub milestones and project board.
- GitHub issues and pull requests.
- PERT and critical path calculations.
- COCOMO I and COCOMO II estimates.
- Team and individual EVM records.
- Sprint 1, Sprint 2 and Sprint 3 burndown charts and evidence.
- Team velocity chart and evidence.
- Team communication and review records.
- Individual implementation and testing evidence.

The supporting evidence document records the status and limitations of the available estimates and measurements.

## 13. Planning Review and Evidence Status

The project planning records were reviewed against the final three-sprint project baseline.

| Planning item | Recorded status |
|---|---|
| Project scope and requirements | Documented across 40 user stories |
| Sprint allocation | Three sprints, 109 story points |
| Team responsibilities | Four team members and their assigned activities documented |
| Planning and story-point estimates | Sprint baselines recorded |
| PERT and critical path | Shashank and Vaishnavi evidence maintained |
| COCOMO I | Shashank evidence updated |
| COCOMO II | Kalyan evidence maintained |
| EVM | Kalyan evidence maintained |
| Sprint burndown | Evidence available for all three sprints |
| Team velocity | Three-sprint comparison completed |
| Risk and mitigation records | Documented in project planning and monitoring records |

Historical daily actual burndown values were not retained for every sprint. The available evidence records confirmed checkpoints and does not claim a complete contemporaneous daily progress history.

Estimation and measurement results must be interpreted using the assumptions and limitations recorded in their respective evidence files.

## 14. Conclusion

Project Planning established the scope, activities, responsibilities, estimates, resources and risks for the Software Bug Tracking and Reporting Tool project.

The project baseline consisted of 40 user stories and 109 story points across three sprints. Planning evidence includes requirements allocation, team responsibilities, Planning Poker estimates, risk records, PERT calculations, COCOMO estimates, EVM calculations, sprint burndown evidence and team velocity records.

All three sprints' assigned implementation and testing work was completed. The planning documentation recognises the contributions of all four team members while preserving the distinction between shared project records and individual evidence.