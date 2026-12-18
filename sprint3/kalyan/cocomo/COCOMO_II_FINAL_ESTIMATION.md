# COCOMO II – Final Project Scope Estimate

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-13 Update EVM and COCOMO II Estimation for Final Project Scope (#63)
**Calculation date:** 14 December 2026
**Previous estimate:** `sprint2/kalyan/cocomo/COCOMO_II_ESTIMATION.md` (9 December 2026, 1.392 KSLOC)

## 1. Purpose

This document updates my Sprint 2 COCOMO II Post-Architecture estimate so that it reflects the final project scope: the shared Flask application together with every individual implementation module delivered in Sprints 1, 2 and 3.

## 2. What Changed Since Sprint 2

| Input | Sprint 2 estimate | Final estimate | Reason |
|---|---|---|---|
| Code counted | Shared `main.py` only | Shared `main.py` + all individual implementation modules (Sprints 1–3) | The final product includes the individual modules, which are separate source code with their own tests |
| Size | 1.392 KSLOC | **3.083 KSLOC** | Measured on 15 December 2026 (Section 3) |
| Scale factors | All Nominal (ΣSF = 18.97) | Unchanged | No evidence that the team, process or architecture changed (Section 5) |
| Effort multipliers | All Nominal (ΠEM = 1.00) | Unchanged | As above |

## 3. Size Measurement

**Method:** physical source lines that contain code. Blank lines and comment-only lines are not counted; docstrings are counted. This is the same rule as the Sprint 2 estimate, and it reproduces the Sprint 2 count of 1,392 SLOC for `main.py` exactly. The committed `main.py`, which includes the fixes for defects INT-01 and DEF-01, is 1,407 SLOC.

**Counted:** the shared Flask application (`main.py`) and every Python module in `sprint*/<member>/implementation/` and `src/`. **Not counted:** tests, documentation and generated files.

**Tool:** `sprint3/kalyan/cocomo/measure_size.py`, run on repository `main` at commit `bb3add1`, after the shared application was committed as `src/bug_tracker/main.py` and Chethan's Sprint 3 modules were merged (output in `SIZE_MEASUREMENT.txt`). Earlier measurements gave 2,933 SLOC (14 December, commit `f1d89ab`, separate copy of `main.py` before the defect fixes) and 2,948 SLOC (14 December, `main.py` committed, before Chethan's Sprint 3 modules).

| Source | Files | SLOC |
|---|---:|---:|
| Shared application `src/bug_tracker/main.py` | 1 | 1,407 |
| Sprint 1 individual modules (Chethan 225, Kalyan 198, Shashank 124, Vaishnavi 153) | 12 | 700 |
| Sprint 2 individual modules (Chethan 110, Kalyan 151, Shashank 79, Vaishnavi 158) | 13 | 498 |
| Sprint 3 individual modules (Chethan 135, Kalyan 122, Vaishnavi 221) | 9 | 478 |
| Other files in `src/bug_tracker/` (placeholder files, all empty) | 4 | 0 |
| **Total** | **39** | **3,083** |
| **Size used** | | **3.083 KSLOC** |

**Scope note:** on 15 December 2026, Sprint 3 code from Shashank was not yet in the repository. Section 8 shows how the estimate changes if the final size grows; the script can be re-run on the final repository to update the figure.

## 4. Model and Formulas

COCOMO II Post-Architecture model (COCOMO II.2000 constants A = 2.94, B = 0.91, C = 3.67, D = 0.28):

- E = B + 0.01 × ΣSF
- Effort (PM) = A × Size^E × ΠEM
- F = D + 0.2 × (E − B)
- Schedule (TDEV) = C × PM^F
- Average staffing = PM / TDEV
- Effort in hours = PM × 152 hours per person-month

## 5. Scale Factors and Effort Multipliers

The ratings are kept at **Nominal**, as in Sprint 2. They were reviewed against what happened during the project:

| Factor | Rating | Value | Review for the final scope |
|---|---|---:|---|
| PREC – Precedentedness | Nominal | 3.72 | Same type of system throughout (a Flask/SQLite REST API) |
| FLEX – Development flexibility | Nominal | 3.04 | Requirements stayed as in `USER_REQUIREMENTS.md` |
| RESL – Architecture / risk resolution | Nominal | 4.24 | Architecture unchanged since Sprint 1 |
| TEAM – Team cohesion | Nominal | 3.29 | Same four-member team |
| PMAT – Process maturity | Nominal | 4.68 | Same sprint process with CMMI Level 2 documentation |
| **ΣSF** | | **18.97** | |

All 17 effort multipliers remain **Nominal = 1.00** (ΠEM = 1.00). Changing a rating would need evidence (for example measured team capability), which the project did not record, so no change is justified.

## 6. Calculation

| Step | Calculation | Result |
|---|---|---:|
| Exponent E | 0.91 + 0.01 × 18.97 | **1.0997** |
| Effort PM | 2.94 × 3.083^1.0997 × 1.00 | **10.14 person-months** |
| Effort in hours | 10.14 × 152 | **≈ 1,541 person-hours** |
| Exponent F | 0.28 + 0.2 × (1.0997 − 0.91) | **0.3179** |
| Schedule TDEV | 3.67 × 10.14^0.3179 | **7.67 months** |
| Average staffing | 10.14 / 7.67 | **1.32 people** |

## 7. Comparison with the Sprint 2 Estimate

| Estimate | Size (KSLOC) | Effort (PM) | Effort (hours) | Schedule (months) | Average staff |
|---|---:|---:|---:|---:|---:|
| Sprint 2 (shared app only) | 1.392 | 4.23 | 643 | 5.80 | 0.73 |
| **Final scope** | **3.083** | **10.14** | **1,541** | **7.67** | **1.32** |

Size grew by a factor of 2.21, but effort grew by 2.40, because the exponent E (1.0997) is greater than 1: COCOMO II models a small diseconomy of scale.

## 8. Sensitivity to Final Size

| Size (KSLOC) | Effort (PM) | Effort (hours) | Schedule (months) | Average staff |
|---:|---:|---:|---:|---:|
| 1.392 (Sprint 2) | 4.23 | 643 | 5.80 | 0.73 |
| 2.933 (first measurement, before the defect fixes) | 9.60 | 1,459 | 7.53 | 1.27 |
| 2.948 (14 December, `main.py` committed) | 9.65 | 1,467 | 7.55 | 1.28 |
| 3.000 | 9.84 | 1,496 | 7.59 | 1.30 |
| **3.083 (measured, 15 December, Chethan's Sprint 3 merged)** | **10.14** | **1,541** | **7.67** | **1.32** |
| 3.500 | 11.66 | 1,772 | 8.01 | 1.45 |

## 9. Comparison with My Actual Effort

My own delivered code (Sprint 1: 198, Sprint 2: 151, Sprint 3: 122 = 471 SLOC, 0.471 KSLOC) gives a model estimate of 1.28 PM (≈ 195 hours). My estimated actual effort for these 13 user stories was 94 hours (`sprint3/kalyan/evm/EARNED_VALUE_MANAGEMENT_FINAL.md`). The model therefore estimates about twice my actual hours. This is expected: COCOMO II is calibrated on full commercial projects, including requirements, design, integration, deployment and management activities that are much smaller in an academic sprint project, and its Nominal ratings were not calibrated for this team.

## 10. Cost

No cost rate was provided, so no monetary cost is calculated. If a rate is agreed: cost = 10.14 × cost per person-month.

## 11. Limitations

1. All ratings are Nominal assumptions; the project has no data to calibrate them.
2. The size is measured on 15 December 2026, before Shashank's Sprint 3 modules were merged; re-run `measure_size.py` on the final repository.
3. The individual modules re-implement user stories that also exist in the shared `main.py`, so part of the counted size is parallel implementation rather than new functionality. Counting only `main.py` gives the lower bound shown in the first row of Section 8.
4. These are model estimates, not actual effort or calendar time.

**Status: final-scope COCOMO II estimate completed using a measured size of 3.083 KSLOC (10.14 PM, 7.67 months).**
