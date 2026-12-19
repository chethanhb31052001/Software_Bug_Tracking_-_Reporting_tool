# Configuration Management – Supporting Evidence

**Project:** Software Bug Tracking and Reporting Tool  
**Module:** CO7095 – Software Measurement and Quality Assurance  
**Framework:** CMMI-DEV v1.3 – Maturity Level 2  
**Process Area:** Configuration Management (CM)  
**Last updated:** 19 December 2026

## 1. Purpose

This document records the evidence supporting Configuration Management (CM) practices followed during development of the Software Bug Tracking and Reporting Tool.

Configuration Management establishes and maintains the integrity of project work products through configuration identification, version control, change control, status accounting and configuration verification.

Evidence is drawn from Git repository history, branches, commits, pull requests, issues and project documentation. Verified activities are distinguished from limitations and items requiring final verification.

## 2. Repository Information

| Item | Details |
|---|---|
| Project | Software Bug Tracking and Reporting Tool |
| Version control | Git |
| Repository hosting | GitHub |
| Repository | https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool |
| Main branch | `main` |
| Latest recorded commit | `c4b8536` |
| Earlier reviewed application baseline | `bb3add1` |
| Remote tracking branch | `origin/main` |
| Development environment | Windows, PowerShell and PyCharm |
| Programming language | Python |

The earlier reviewed application baseline was `bb3add1`. Subsequent repository work was pushed to `main` in commit `c4b8536`, which records the organisation of Shashank's Sprint 3 evidence and the update to the team regression record.

The earlier equality of local `main` and `origin/main` at `bb3add1` must not be treated as the current branch position after subsequent commits.

## 3. Configuration Item Identification

The project treats the following artefacts as configuration items:

| Configuration item | Repository location or record | Purpose |
|---|---|---|
| Application source code | `src/` and sprint implementation directories | Application functionality |
| Test packages | `tests/` and sprint-specific test directories | Unit, integration and acceptance testing |
| Requirements | `USER_REQUIREMENTS.md` and related records | User stories and acceptance criteria |
| Project documentation | `README.md` and `docs/` | Project instructions and records |
| CMMI documentation | `docs/cmmi_level_2/` | Process-area documentation and evidence |
| Measurement evidence | `docs/measurement/` and sprint evidence directories | Quality and project measurement records |
| Dependencies and settings | Project configuration files | Environment and dependency management |
| Repository history | Git commits and branches | Version and change traceability |
| Change records | GitHub Issues and pull requests | Work assignment, review and integration history |

Configuration items are maintained in the repository where tracked by Git. Local untracked files are not automatically part of the committed configuration baseline.

## 4. Repository and Branch Management

GitHub is used as the central repository for shared project work. Branches separate development and documentation changes before integration into the main branch.

### 4.1 Branch management evidence

Branch information has previously been inspected using:

```powershell
git branch -a
git branch -vv
```

The recorded branch information included:

- `main`
- `cmmi-level-2-process-area-documentation`
- `10-s1-10-repo-skeleton-and-test-package-folders`
- `12-s1-12-cmmi-evidence-folder`
- `sprint3-chethan-implementation`
- `backup-before-sync-1283732`
- `backup/sprint1-pr-before-conflict-resolution`

The remote branch listing also included `KalyanKolapalli-patch-1`, `shashank-sprint1-sprint2`, `sprint2-kalyan-evidence` and `sprint2-chethan-ur06-09-10`.

These names are historical inspection evidence, not confirmation that every branch remains available in the latest repository state.

### 4.2 Branch management limitations

Branch commands establish branch names and configured upstream relationships at the time of inspection. They do not establish that every historical user-story branch required by the assignment remains available.

The current branch list should be checked against assignment requirements before submission. GitHub branch protection, mandatory approvals and status checks also require verification in the GitHub repository settings; local Git branch output does not establish whether these controls were enabled.

## 5. Commit and Version Control Evidence

Git records the history of changes to tracked repository files.

The following commands were used during configuration reviews:

```powershell
git log --oneline --decorate -15
git branch -a
git branch -vv
git status --short
```

The repository history provides:

- Contributor and commit identification.
- Commit messages describing changes.
- Change history for tracked files.
- Links between implementation work and pull-request integration.
- A means of comparing versions of project artefacts.

The latest recorded commit is `c4b8536`. The earlier application integration baseline `bb3add1` remains relevant to the historical regression evidence recorded against that baseline.

Commit history supports change traceability. A commit alone does not demonstrate that a requirement has passed acceptance testing.

## 6. Pull Request and Integration Evidence

Pull requests are used to propose, review and integrate changes into the shared repository.

| Pull request | Activity | Recorded status |
|---|---|---|
| PR #15 | Repository skeleton and test package structure | Merged |
| PR #16 | CMMI evidence folder setup | Merged |
| PR #18 | Requirements Management documentation | Merged |
| PR #39 | CMMI process-area documentation changes | Merged |
| PR #42 | Chethan Sprint 1 implementation and evidence | Merged |
| PR #43 | Chethan Sprint 2 implementation and evidence | Merged |
| PR #80 | Sprint 3 review and retrospective | Merged |
| PR #81 | Shared application and defect fixes | Merged |
| PR #82 | Chethan Sprint 3 implementation and evidence | Merged |
| PR #85 | Shashank Sprint 3 implementation and evidence | Merged |
| PR #86 | PERT and COCOMO I evidence updates | Merged |

PR #39 was previously recorded as open in an earlier evidence document. Its status was subsequently updated to merged, with merge commit `eca8d25`.

PRs #42, #43 and #82 provide integration evidence for Chethan's individual Sprint 1, Sprint 2 and Sprint 3 implementation and testing contributions.

PR #81 records shared application and defect-fix integration. PR #80 records Sprint 3 review and retrospective work. PR #85 and PR #86 provide further evidence of Shashank's Sprint 3 and estimation-documentation work.

The latest recorded commit `c4b8536` follows the earlier `bb3add1` application baseline.

A merged pull request demonstrates that its proposed changes were integrated into the target branch. It does not, by itself, prove that every associated requirement was accepted or that all tests passed.

## 7. Change Control Evidence

Changes to project files are managed using GitHub Issues, branches, commits and pull requests.

The change-control process uses:

- GitHub Issue descriptions and assignments to record planned work.
- Branches to separate development activities.
- Commits to record changes to tracked files.
- Pull requests to propose changes for integration.
- Review comments and change requests where applicable.
- Merge records to identify integration into the target branch.

Examples include PR #18 for Requirements Management documentation, PR #39 for CMMI process-area documentation, PRs #42 and #43 for Chethan's earlier sprint contributions, and PRs #80, #81, #82, #85 and #86 for Sprint 3 and supporting evidence activities.

These records support change traceability across the three sprints. Significant changes should remain linked to relevant issues, implementation records, tests and review outcomes where those records are available.

## 8. Repository Structure Verification

The CMMI documentation is organised under:

```text
docs/
└── cmmi_level_2/
    ├── README.md
    ├── 01_requirements_management/
    ├── 02_project_monitoring_and_control/
    ├── 03_project_planning/
    ├── 04_configuration_management/
    ├── 05_measurement_and_analysis/
    └── 06_process_and_product_quality_assurance/
```

The final audit document is maintained separately at the `docs/cmmi_level_2/` level rather than assuming that a `07_final_audit/` directory exists.

The structure can be checked using:

```powershell
tree docs\cmmi_level_2 /F
```

This helps identify missing, duplicated or misplaced documentation and supports verification of the final submission structure.

## 9. Configuration Verification and Working-Tree Status

Configuration verification includes reviewing:

- Repository contents and directory structure.
- Branch names and upstream relationships.
- Commit history and merge records.
- Pull-request changes and integration status.
- GitHub Issue associations.
- Documentation consistency.
- Test files and project configuration.
- Local modifications and untracked files.

The working-tree state can be inspected using:

```powershell
git status --short
```

An earlier inspection identified modified documentation and untracked files, including `main.py`, `test_main.py` and `markdown_backup_before_encoding_fix/`.

That earlier output is historical evidence and does not establish the current working-tree state. The current status must be inspected before submission.

Modified and untracked files should be reviewed individually. Intended project evidence should be preserved, while unrelated local files should not be included automatically in the committed submission. A clean working tree is not claimed by this document.

GitHub branch protection, mandatory approvals and status checks also remain unverified unless confirmed directly through the repository settings.

## 10. Sprint-wise Team Configuration Management Evidence

Configuration Management activities were performed throughout all three project sprints.

| Sprint | Team activities | Supporting evidence |
|---|---|---|
| Sprint 1 | Initial repository structure, test package organisation, requirements documentation, implementation, testing and integration | PRs #15, #16, #18 and #42, together with other members' implementation and testing records |
| Sprint 2 | Continued implementation and testing, CMMI process documentation, change integration and individual contribution evidence | PR #39, PR #43 and relevant team implementation, testing and repository records |
| Sprint 3 | Continued implementation, shared application integration, defect correction, testing, review, retrospective and individual contribution evidence | PRs #80, #81, #82, #85 and #86, together with other team members' implementation and testing records |

This is team-level Configuration Management evidence. Individual pull requests identify particular contributions and should not be interpreted as the complete record of the team's work.

## 11. Team Roles and Individual Contributions

Configuration Management and the CMMI documentation apply to the whole project team. Each member contributed according to their assigned project responsibilities.

| Team member | Responsibilities and supporting contributions |
|---|---|
| Chethan | Assigned Sprint 1, Sprint 2 and Sprint 3 implementation and testing; CMMI Level 2 documentation audit; sprint burndown charts; team velocity evidence. Individual implementation evidence includes PRs #42, #43 and #82. |
| Shashank | Assigned implementation and testing; PERT time calculations; COCOMO I estimation evidence. Supporting updates include PRs #85 and #86. |
| Vaishnavi | Assigned implementation and testing; PERT network diagram and critical-path evidence. |
| Kalyan | Assigned backend implementation and testing; Earned Value Management evidence; COCOMO II estimation evidence. |

Individual responsibilities are distinct from shared team activities. The team's CMMI process documentation, project monitoring, configuration control and quality assurance cover the combined work of all four members.

Individual implementation and testing evidence should be traced to the relevant user stories, code paths, commits, pull requests and test records. Team-level evidence should not be attributed exclusively to one member.

## 12. Configuration Management Review Limitations

The available Git and GitHub records provide evidence of version control, repository organisation, change integration and project history.

The following points must be treated as verification limitations rather than assumed completed controls:

| Area | Evidence limitation |
|---|---|
| Historical branches | Earlier branch listings do not establish the current availability of every required branch. |
| Repository protection | Local Git commands do not establish whether GitHub branch protection or mandatory reviews were enabled. |
| Pull-request review | A merged status does not independently establish the content or completeness of review activity. |
| Issue traceability | Commit and pull-request records do not automatically establish complete Issue-to-requirement traceability. |
| Working-tree status | Earlier modified and untracked files do not establish the current working-tree state. |
| Final configuration baseline | The final submitted repository state must be identified and checked before submission. |

These limitations should be reported accurately. They should not be described as completed verification unless supporting evidence is available.

## 13. Conclusion

Git and GitHub provide the mechanisms used by the team to identify configuration items, manage versions, control changes and maintain repository history.

The repository structure, branches, commits, pull requests and issue records provide supporting evidence of Configuration Management activities across all three sprints and contributions from all four team members.