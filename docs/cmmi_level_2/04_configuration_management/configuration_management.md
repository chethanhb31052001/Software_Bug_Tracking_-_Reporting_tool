# Configuration Management (CM)

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Configuration Management (CM)  
**Last updated:** 19 December 2026

## 1. Purpose

This document describes the Configuration Management practices followed by the four-member team during development of the Software Bug Tracking and Reporting Tool.

The purpose of Configuration Management is to establish and maintain the integrity of project work products by identifying, controlling, tracking and reviewing changes throughout the software development lifecycle.

The team uses Git and GitHub to manage application source code, documentation, test files, configuration files and other project artefacts.

Configuration Management is applied across all three project sprints and covers the work of all four team members.

## 2. Configuration Management Objectives

The main objectives are:

- Maintain version control of project files.
- Identify and organise important project artefacts.
- Maintain a consistent repository structure.
- Track changes made by all individual team members.
- Control changes through branches and pull requests.
- Support review and integration of proposed changes.
- Maintain a history of project development.
- Maintain traceability between requirements, issues, branches, commits and pull requests.
- Support configuration verification and audits.
- Preserve project evidence and identify configuration inconsistencies.

These objectives apply to the entire project and are shared responsibilities of all four team members.

## 3. Configuration Identification

Configuration items are the files and artefacts that need to be controlled throughout the project.

The following items are treated as configuration items:

| Configuration item | Description |
|---|---|
| Python source code | Application modules and backend functionality |
| Test files | Unit, black-box, white-box, integration and acceptance tests |
| Project documentation | README, planning and project reports |
| Requirements documentation | `USER_REQUIREMENTS.md` and acceptance criteria |
| CMMI documentation | Process-area documents and supporting evidence |
| Measurement records | Burndown, velocity, EVM and estimation evidence |
| Configuration files | Python dependencies and project settings |
| GitHub repository | Central location for shared project artefacts |
| Git branches | Separate development and documentation activities |
| Pull requests | Records of proposed changes and integration |
| GitHub Issues | Records of requirements, assigned tasks and changes |
| Project milestones and board | Sprint planning and progress records |

Configuration items are maintained in the project GitHub repository where they are tracked by Git.

Local modifications and untracked files are reviewed separately before being included in the final submission. They are not automatically treated as part of the committed repository baseline.

## 4. Repository Management

The project uses GitHub as its central version-control platform.

Repository: [Software Bug Tracking and Reporting Tool](https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool)

The repository contains application source code, test packages, documentation and project evidence.

Important repository areas include:

- `src/` – application source code.
- `tests/` – test packages and test cases.
- `docs/` – project and CMMI documentation.
- `sprint1/`, `sprint2/` and `sprint3/` – sprint-specific implementation and supporting evidence.
- `README.md` – project setup and execution instructions.
- GitHub Issues and Projects – work tracking and task management.

All four team members contribute to the shared repository according to their assigned responsibilities.

Changes to tracked repository files are maintained through Git version control.

## 5. Branch Management

Git branches are used to separate development and documentation activities and reduce the risk of uncontrolled changes to the main project.

The team maintains a main branch and uses separate branches for development and documentation activities.

Examples of branches identified during repository reviews include:

- `main`
- `cmmi-level-2-process-area-documentation`
- `10-s1-10-repo-skeleton-and-test-package-folders`
- `12-s1-12-cmmi-evidence-folder`
- `sprint3-chethan-implementation`
- `sprint2-chethan-ur06-09-10`

Additional team branches were also identified in local and remote branch listings.

The branch-management workflow is:

1. Identify the development or documentation task.
2. Create or use an appropriate branch.
3. Make the required changes.
4. Commit changes with meaningful commit messages.
5. Push the branch to the remote GitHub repository.
6. Submit a pull request where integration is required.
7. Review proposed changes and address relevant comments.
8. Merge approved changes into the appropriate target branch.
9. Maintain the associated issue, branch and pull-request records.

Branches associated with user stories should be linked to their relevant GitHub Issues where applicable.

Branch-retention requirements must be checked against the assignment instructions and actual branch inventory. Historical local and remote branch listings do not, by themselves, prove that every required branch remains available.

Branch protection and mandatory review rules should only be reported as enabled when confirmed through the corresponding GitHub repository settings.

## 6. Version Control and Commit Management

Git is used to maintain a history of changes to project files.

All four team members are responsible for maintaining version control of their respective contributions.

Commit messages should describe the work performed.

Examples of commit-message descriptions include:

- `Add project planning documentation`
- `Add CMMI Level 2 monitoring evidence`
- `Implement bug reporting functionality`
- `Add test cases for bug status updates`

Commit history provides information about:

- Which files were changed.
- When changes were made.
- Which contributor made the changes.
- The sequence of project modifications.
- How changes relate to later integration.

The following commands support repository verification:

```powershell
git log --oneline --decorate -15
git branch -a
git branch -vv
git status --short
```

The latest recorded repository commit in the reviewed evidence is `c4b8536`. The earlier application integration baseline `bb3add1` remains relevant to historical regression evidence.

Commit history supports traceability and configuration audits. However, a commit alone does not establish that a requirement has passed acceptance testing.

## 7. Change Control

Changes to project artefacts are managed using GitHub Issues, branches, commits and pull requests.

The team follows this change-control workflow:

1. Identify the required change.
2. Record or associate the change with a relevant GitHub Issue where applicable.
3. Make the change in the appropriate branch.
4. Commit and push the updated files.
5. Submit a pull request describing the changes.
6. Review the proposed changes.
7. Address relevant review comments.
8. Merge approved changes into the target branch.
9. Update associated project records and documentation.

Changes to requirements, user stories, sprint allocations or project documentation should also be reflected in the relevant tracking records.

The process applies to changes made by every team member.

Examples of change-control evidence include PR #18 for Requirements Management documentation, PR #39 for CMMI documentation, and implementation and integration pull requests from the three sprints.

This approach provides traceability between planned work, implementation changes and repository integration.

## 8. Pull Request and Code Review Management

Pull requests are used to propose and integrate changes into the shared repository.

The review process supports the identification of:

- Incorrect or incomplete implementation.
- Missing documentation.
- Unintended changes.
- Inconsistent coding practices.
- Missing or incomplete tests.
- Conflicts with existing project work.

A pull request should include:

- A descriptive title.
- A summary of the changes.
- Related GitHub Issue references where applicable.
- Relevant testing information.
- Supporting evidence required for review.

The following pull requests provide recorded evidence of repository and project activities:

| Pull request | Activity | Recorded status |
|---|---|---|
| PR #15 | Repository skeleton and test package structure | Merged |
| PR #16 | CMMI evidence folder setup | Merged |
| PR #18 | Requirements Management documentation | Merged |
| PR #39 | CMMI process-area documentation | Merged |
| PR #42 | Chethan Sprint 1 implementation and evidence | Merged |
| PR #43 | Chethan Sprint 2 implementation and evidence | Merged |
| PR #80 | Sprint 3 review and retrospective | Merged |
| PR #81 | Shared application and defect fixes | Merged |
| PR #82 | Chethan Sprint 3 implementation and evidence | Merged |
| PR #85 | Shashank Sprint 3 implementation and evidence | Merged |
| PR #86 | PERT and COCOMO I evidence updates | Merged |

PR #39 was initially recorded as open in earlier documentation. It was subsequently merged with commit `eca8d25`.

PRs #42, #43 and #82 identify Chethan's individual implementation and testing contributions. PR #85 and PR #86 provide further evidence of Shashank's Sprint 3 and estimation-documentation activities.

These individual pull requests are not the complete record of all team development activities.

A merged pull request demonstrates integration of its proposed changes. It does not automatically demonstrate acceptance of every related user story.

## 9. Configuration Status Accounting

Configuration status accounting records the current state and history of controlled project artefacts.

The team uses the following information:

- Repository commit history.
- Branch history.
- Pull-request records.
- GitHub Issue activity.
- Project milestones.
- Scrum board status.
- File and directory structure.
- Testing and integration evidence.

These records help identify which changes have been made, which work products have been updated and whether changes have been integrated.

The status of a change should distinguish between:

- Planned.
- In progress.
- Awaiting review.
- Approved.
- Merged.
- Tested.
- Acceptance verified.

These statuses must be supported by the relevant GitHub or project evidence. A merged status should not automatically be treated as acceptance verification.

The team uses repository history, project tracking records and sprint reviews to support configuration status reviews.

## 10. Configuration Verification and Audit

Configuration verification checks whether controlled project artefacts are maintained correctly and whether changes are traceable.

The team reviews:

- Whether required files are present in the repository.
- Whether the repository structure is consistent.
- Whether user-story branches are associated with their issues where applicable.
- Whether changes have corresponding commits.
- Whether pull requests describe the proposed changes.
- Whether review records are available where required.
- Whether merged changes are present in the target branch.
- Whether required project branches are retained.
- Whether documentation reflects the current project state.
- Whether local and remote repository states are understood before submission.
- Whether implementation and test evidence can be traced to the relevant changes.

GitHub history and repository contents provide supporting evidence for these checks.

Configuration audits help identify missing files, untracked changes, incorrect versions and inconsistencies between project records.

The final configuration audit should record the reviewer, review date, findings, corrective actions and verification results.

## 11. Configuration Management Across All Three Sprints

Configuration Management was applied throughout the three project sprints.

| Sprint | Team configuration-management activities | Supporting evidence |
|---|---|---|
| Sprint 1 | Initial repository structure, test package organisation, requirements documentation, implementation, testing and integration | PRs #15, #16, #18 and #42, together with other team members' implementation and testing records |
| Sprint 2 | Continued implementation and testing, CMMI documentation, version control and pull-request integration | PR #39, PR #43 and relevant team members' implementation, testing and repository records |
| Sprint 3 | Continued development, shared application integration, defect correction, testing, sprint review, retrospective and documentation | PRs #80, #81, #82, #85 and #86, together with other team members' implementation and testing records |

The activities in this table represent the work of the entire team.

Individual pull requests provide evidence of particular contributions and do not replace the wider team repository and integration history.

The team maintains repository history throughout the project to support traceability and final assessment.

## 12. Roles and Responsibilities

Configuration Management is a shared project responsibility. All four team members are responsible for maintaining the integrity of their own contributions and following the repository workflow.

| Team member | Responsibilities and supporting contributions |
|---|---|
| Chethan | Assigned implementation and testing; CMMI Level 2 documentation audit; sprint burndown charts; team velocity evidence. Individual implementation evidence includes PRs #42, #43 and #82. |
| Shashank | Assigned implementation and testing; PERT time calculations and COCOMO I estimation evidence. |
| Vaishnavi | Assigned implementation and testing; PERT network diagram and critical-path evidence. |
| Kalyan | Assigned backend implementation and testing; Earned Value Management and COCOMO II estimation evidence. |

All members are responsible for:

- Maintaining appropriate branches.
- Committing changes regularly.
- Associating changes with relevant GitHub Issues where applicable.
- Providing meaningful commit messages.
- Submitting pull requests where required.
- Participating in reviews as appropriate.
- Resolving merge conflicts affecting their work.
- Updating relevant documentation and tests.
- Maintaining the traceability of their contributions.

The team collectively maintains the shared repository and reviews significant project changes.

Chethan's responsibility for the CMMI documentation audit does not mean that the CMMI process itself belongs to one individual. The process documentation describes the practices and evidence of the whole project team.

## 13. Supporting Evidence

Configuration Management is supported by the following project records:

- GitHub repository and directory structure.
- Local and remote Git branch listings.
- Git commit history.
- GitHub Issues and their associated branches.
- Pull-request descriptions and review records.
- Pull-request merge history.
- README and project documentation.
- Test files and execution evidence.
- Sprint milestones and project activity.
- Configuration evidence maintained in `docs/cmmi_level_2/04_configuration_management/configuration_evidence.md`.

Important pull-request references include:

| Evidence | Reference |
|---|---|
| Repository setup and initial structure | PR #15 |
| CMMI evidence folder setup | PR #16 |
| Requirements Management documentation | PR #18 |
| CMMI process-area documentation | PR #39 |
| Chethan Sprint 1 implementation and evidence | PR #42 |
| Chethan Sprint 2 implementation and evidence | PR #43 |
| Sprint 3 review and retrospective | PR #80 |
| Sprint 3 shared application and defect fixes | PR #81 |
| Chethan Sprint 3 implementation and evidence | PR #82 |
| Shashank Sprint 3 implementation and evidence | PR #85 |
| PERT and COCOMO I evidence updates | PR #86 |

These records support configuration identification, change control, version management and configuration verification.

## 14. Evidence Limitations

The available repository history demonstrates configuration-management activities across all three sprints.

Some controls cannot be established solely from the available local Git evidence:

| Area | Evidence limitation |
|---|---|
| Historical branches | Earlier branch listings do not establish the current availability of every required branch. |
| Repository protection | Local Git commands do not establish whether GitHub branch protection or mandatory reviews were enabled. |
| Pull-request review | A merged status does not independently establish the content or completeness of review activity. |
| Issue traceability | Commit and pull-request records do not automatically establish complete Issue-to-requirement traceability. |
| Working-tree status | Earlier modified and untracked files do not establish the current working-tree state. |
| Final configuration baseline | The final submitted repository state must be identified and checked before submission. |

These limitations should be reported accurately. They should not be described as completed verification unless supporting evidence is available.

## 15. Conclusion

The four-member team uses Git and GitHub to identify, control, track and review project configuration items.

Branches, commits, pull requests, issues and repository history provide traceability for changes made throughout all three project sprints.

The Configuration Management practices support the integrity, consistency and controlled integration of project work products.