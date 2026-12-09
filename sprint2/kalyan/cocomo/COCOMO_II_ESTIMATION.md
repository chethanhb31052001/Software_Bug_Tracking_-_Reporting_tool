# COCOMO II – Post-Architecture Effort and Schedule Estimate

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 2 (24 November – 14 December 2026)
**Related issue:** S2-15 Perform COCOMO II Estimation
**Calculation date:** 9 December 2026

## 1. Purpose

This document estimates the effort and schedule of the Software Bug Tracking and Reporting Tool using the COCOMO II Post-Architecture model. It complements Shashank's COCOMO I estimate in `sprint2/shashank/cocomo/COCOMO_I_ESTIMATION.md` (submitted in PR #41).

## 2. Size Measurement

The COCOMO I document used 1.0 KLOC as a worked example because the shared `src/bug_tracker/` files in the repository are empty. This estimate uses a measured size instead.

| Item | Value |
|---|---|
| File measured | Shared Flask application `main.py` (the version used for the shared `test_main.py` run) |
| Files excluded | `test_main.py`, individual sprint folders, generated files |
| Counting method | Physical non-blank, non-comment source lines |
| Total lines | 1,398 |
| Blank lines | 6 |
| Comment lines | 0 |
| **Source lines (SLOC)** | **1,392** |
| **Size used** | **1.392 KSLOC** |

## 3. Model and Formulas

COCOMO II Post-Architecture model (COCOMO II.2000 constants A = 2.94, B = 0.91, C = 3.67, D = 0.28):

- E = B + 0.01 × ΣSF
- Effort (PM) = A × Size^E × ΠEM
- F = D + 0.2 × (E − B)
- Schedule (TDEV) = C × PM^F
- Average staffing = PM / TDEV

## 4. Scale Factors

All scale factors are rated **Nominal**. This is a stated assumption for a small academic team using familiar tools and a defined sprint process.

| Scale factor | Description | Rating | Value |
|---|---|---|---:|
| PREC | Precedentedness | Nominal | 3.72 |
| FLEX | Development flexibility | Nominal | 3.04 |
| RESL | Architecture / risk resolution | Nominal | 4.24 |
| TEAM | Team cohesion | Nominal | 3.29 |
| PMAT | Process maturity | Nominal | 4.68 |
| **ΣSF** | | | **18.97** |

## 5. Effort Multipliers

All 17 Post-Architecture effort multipliers (RELY, DATA, CPLX, RUSE, DOCU, TIME, STOR, PVOL, ACAP, PCAP, PCON, APEX, PLEX, LTEX, TOOL, SITE, SCED) are rated **Nominal = 1.00**, so ΠEM = 1.00.

## 6. Calculation

| Step | Calculation | Result |
|---|---|---:|
| Exponent E | 0.91 + 0.01 × 18.97 | **1.0997** |
| Effort PM | 2.94 × 1.392^1.0997 × 1.00 | **4.23 person-months** |
| Effort in hours | 4.23 × 152 hours per person-month | **≈ 643 person-hours** |
| Exponent F | 0.28 + 0.2 × (1.0997 − 0.91) | **0.3179** |
| Schedule TDEV | 3.67 × 4.23^0.3179 | **5.80 months** |
| Average staffing | 4.23 / 5.80 | **0.73 people** |

## 7. Comparison with COCOMO I (same measured size)

| Model | Effort (PM) | Schedule (months) | Average staff |
|---|---:|---:|---:|
| COCOMO I Basic Organic (1.392 KLOC) | 3.40 | 3.98 | 0.85 |
| COCOMO II Post-Architecture, Nominal (1.392 KSLOC) | 4.23 | 5.80 | 0.73 |

COCOMO II gives a higher effort because its exponent E (1.0997) is greater than 1, which models a diseconomy of scale, and because its constants are calibrated for a full professional development process.

## 8. Sensitivity to Size

| Size (KSLOC) | Effort (PM) | Schedule (months) | Average staff |
|---:|---:|---:|---:|
| 1.0 | 2.94 | 5.17 | 0.57 |
| 1.392 (measured) | 4.23 | 5.80 | 0.73 |
| 2.0 | 6.30 | 6.59 | 0.96 |
| 3.0 | 9.84 | 7.59 | 1.30 |

## 9. Cost

No cost rate was provided, so no monetary cost is calculated. If a rate is agreed: cost = 4.23 × cost per person-month.

## 10. Limitations

1. All ratings are Nominal assumptions and should be reviewed by the team.
2. The size counts only the shared Flask `main.py`; individual sprint modules are not included.
3. These are model estimates, not actual effort or calendar time. The team's real plan is three sprints with four members.

**Status: COCOMO II estimate completed using a measured size of 1.392 KSLOC.**
