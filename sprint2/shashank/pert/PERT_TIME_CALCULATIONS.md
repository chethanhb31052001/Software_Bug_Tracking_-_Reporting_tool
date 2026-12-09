# PERT Time Estimation and Schedule

## 1. Source basis and limitation
The project plan identifies a Python Software Bug Tracking and Reporting Tool, four team members, 40 user stories and three sprints. It records Sprint 1 as 2–23 November 2026 and Sprint 2 as 24 November–14 December 2026. The planning evidence explicitly lists PERT network and critical-path calculations as outstanding. No activity-level optimistic, most likely or pessimistic durations, dependencies, or approved network were supplied. The estimates below are therefore a **proposed planning scenario**, not historical actuals or approved team estimates.

## 2. PERT formula
For each activity:

**Expected duration (TE) = (O + 4M + P) / 6**

where O = optimistic duration, M = most likely duration and P = pessimistic duration. Units below are working days. Variance = ((P − O) / 6)^2.

## 3. Proposed activity estimates
| ID | Activity | Predecessor | O | M | P | Expected TE | Variance |
|---|---|---|---:|---:|---:|---:|---:|
| A | Confirm scope and requirements | — | 1 | 2 | 3 | 2.00 | 0.11 |
| B | Design data model and application structure | A | 1 | 2 | 4 | 2.17 | 0.25 |
| C | Implement authentication and project access | B | 2 | 4 | 6 | 4.00 | 0.44 |
| D | Implement bug reporting and priority fields | B | 2 | 4 | 7 | 4.17 | 0.69 |
| E | Integrate modules and validate interfaces | C, D | 1 | 3 | 5 | 3.00 | 0.44 |
| F | Execute system tests and fix defects | E | 2 | 4 | 7 | 4.17 | 0.69 |
| G | Prepare evidence and final review | F | 1 | 2 | 3 | 2.00 | 0.11 |

Example for activity D: TE = (2 + 4×4 + 7) / 6 = 25/6 = **4.17 working days**.

## 4. Network and critical path (based on the proposed dependencies)
Network: Start → A → B → (C and D in parallel) → E → F → G → Finish.

Path A–B–C–E–F–G = 2.00 + 2.17 + 4.00 + 3.00 + 4.17 + 2.00 = **17.34 working days**.

Path A–B–D–E–F–G = 2.00 + 2.17 + 4.17 + 3.00 + 4.17 + 2.00 = **17.51 working days**.

Under these assumptions, the proposed critical path is **A–B–D–E–F–G**, with an expected duration of approximately **17.51 working days**. Activity C has approximately 0.17 working days of float relative to D. This is a simplified network and must be checked against actual task sequencing and resource constraints.

## 5. Interpretation
The schedule is a planning estimate only. It is not a claim that these activities took these durations, nor does it replace the approved sprint calendar. The existing project plan's sprint dates and story-point totals remain the source records for sprint planning.

## 6. Evidence required to finalise
The team should confirm the activity list, dependencies and O/M/P values; retain the Planning Poker or estimation discussion; update the network if dependencies change; and compare estimated durations with actual task dates. Once confirmed, replace the proposed scenario with the team's agreed PERT baseline.

**Status: worked PERT calculation prepared; team validation of estimates and dependencies pending.**
