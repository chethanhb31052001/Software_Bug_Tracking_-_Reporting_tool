# COCOMO I – Preliminary Project Effort Estimation

## 1. Purpose and source basis
This is a preliminary planning estimate for the Software Bug Tracking and Reporting Tool (CO7095). The repository planning documents describe a Python project, 40 user stories, three sprints and 109 planned story points. They do **not** provide a measured delivered KLOC count, historical productivity data or a completed source-code baseline. Therefore, the calculation below is a transparent scenario, not a measured estimate of the finished application.

## 2. Project characteristics and model selection
Basic COCOMO I is used with the **organic** development mode as an illustrative fit for a relatively small academic project developed by a small team using familiar tools. This mode selection is an assumption and should be confirmed by the team. Basic COCOMO does not include cost-driver adjustment; Intermediate COCOMO would require rating the cost drivers.

Organic-mode equations:
- Effort (E) = 2.4 × (KLOC)^1.05 person-months
- Development time (TDEV) = 2.5 × (E)^0.38 months
- Average staffing = E / TDEV persons

## 3. Input assumption
Because no non-empty shared application source files or measured KLOC were supplied in the latest repository ZIP, use **1.0 KLOC solely as a worked example**. It is not a claim that the project contains 1,000 lines of completed code. Recalculate when a stable, non-empty source baseline is available. Count executable source lines only; exclude comments, blank lines, generated files and tests, and document the counting tool and included files.

## 4. Worked calculation (illustrative only)
KLOC = 1.0

Effort = 2.4 × (1.0)^1.05 = **2.40 person-months**

Development time = 2.5 × (2.40)^0.38 = **approximately 3.50 months**

Average staffing = 2.40 / 3.50 = **approximately 0.69 persons**

These outputs are model estimates, not actual team effort, elapsed calendar time or a commitment. The team's approved plan describes three sprints and four members; COCOMO's average staffing output should not be interpreted as the actual team size.

## 5. Sensitivity to assumed size
| Assumed size | Effort (PM) | Development time (months) | Average staff |
|---:|---:|---:|---:|
| 1 KLOC | 2.40 | 3.50 | 0.69 |
| 2 KLOC | 4.97 | 4.52 | 1.10 |
| 3 KLOC | 7.59 | 5.27 | 1.44 |

Values are rounded and are scenario comparisons, not measured project results.

## 6. Limitations and actions
1. Obtain a complete, non-empty source-code baseline from the team repository.
2. Agree which files and languages are included in KLOC counting.
3. Record the measured KLOC and recalculate the equations.
4. Confirm the development mode with the team and justify it against project characteristics.
5. If required by the coursework, complete Intermediate COCOMO separately using evidenced cost-driver ratings.

## 7. Evidence status
**Status: preliminary calculation completed; final project-specific COCOMO estimate is pending measured KLOC and team validation.** The current repository ZIP has empty shared application `.py` files, so it does not support a defensible actual KLOC measurement.
