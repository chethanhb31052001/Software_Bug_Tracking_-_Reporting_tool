# COCOMO I – Final Project Effort Estimation

## 1. Purpose and Source Basis

This document presents the updated Basic COCOMO I effort estimation for the Software Bug Tracking and Reporting Tool developed for CO7095 – Software Measurement and QA.

The project planning documentation confirms:
- 40 user stories.
- Three development sprints.
- Four team members.
- 109 planned story points.
- Python-based application development.

The previous estimate used an illustrative 1.0 KLOC assumption because a complete source-code measurement was unavailable. This document replaces that assumption with a measured source-code size from the current repository.

## 2. Project Characteristics and Model Selection

Basic COCOMO I is used with the Organic development mode.

Organic mode is selected as an illustrative fit because the project is a relatively small academic software application developed by a four-member team using familiar development tools and technologies.

This classification is a modelling assumption and should be reviewed by the team.

### Basic COCOMO I equations

Effort:

E = 2.4 × (KLOC)^1.05 person-months

Development time:

TDEV = 2.5 × (E)^0.38 months

Average staffing:

Average Staffing = E / TDEV

Basic COCOMO I does not include the cost-driver adjustment used by Intermediate COCOMO.

## 3. Source Code Size Measurement

The source-code size was measured using the team's Python measurement utility:

`sprint3/kalyan/cocomo/measure_size.py`

### Measurement method

The script uses Python tokenisation to count physical source lines containing code.

The measurement:
- Excludes blank lines.
- Excludes comment-only lines.
- Includes docstrings.
- Excludes test files.
- Excludes documentation.
- Excludes generated files.
- Includes the shared Flask application and individual implementation modules from Sprints 1, 2 and 3.

### Measured source size

| Source component | Number of files | SLOC |
|---|---:|---:|
| Shared application (`main.py`) | 1 | 1,548 |
| Sprint 1 individual implementation modules | 12 | 700 |
| Sprint 2 individual implementation modules | 13 | 498 |
| Sprint 3 individual implementation modules | 9 | 478 |
| Other source files in `src` | 4 | 0 |
| **Total** | **39** | **3,224** |

Therefore:

KLOC = 3,224 / 1,000 = **3.224 KSLOC**

The measurement was executed against the current local repository on 18 December 2026.

**Scope limitation:** The individual implementation modules contain some functionality that is also represented in the shared application. Consequently, the measurement includes parallel implementations and should not be interpreted as 3,224 lines of entirely unique functionality.

## 4. Final COCOMO I Calculation

Measured project size:

KLOC = 3.224

### Step 1: Calculate effort

E = 2.4 × (3.224)^1.05

E = **8.20 person-months**

### Step 2: Calculate development time

TDEV = 2.5 × (8.20)^0.38

TDEV = **5.56 months**

### Step 3: Calculate average staffing

Average Staffing = 8.20 / 5.56

Average Staffing = **1.47 persons**

### Final estimation results

| Metric | Result |
|---|---:|
| Project size | 3.224 KSLOC |
| Estimated effort | 8.20 person-months |
| Estimated development time | 5.56 months |
| Average staffing | 1.47 persons |

These are model-derived estimates, not actual recorded team effort or elapsed project duration.

## 5. Sensitivity Analysis

The following table illustrates how estimated effort and development time change with different project sizes.

| Project size (KLOC) | Effort (person-months) | Development time (months) | Average staffing |
|---:|---:|---:|---:|
| 1.000 | 2.40 | 3.49 | 0.69 |
| 1.392 | 3.40 | 3.98 | 0.85 |
| 2.000 | 4.97 | 4.60 | 1.08 |
| 3.000 | 7.61 | 5.40 | 1.41 |
| **3.224** | **8.20** | **5.56** | **1.47** |
| 3.500 | 8.94 | 5.75 | 1.56 |

The results demonstrate that estimated effort increases as the project size increases.

## 6. Comparison with the Earlier Estimate

| Measurement | Previous illustrative estimate | Updated estimate |
|---|---:|---:|
| Project size | 1.000 KLOC | 3.224 KLOC |
| Effort | 2.40 PM | 8.20 PM |
| Development time | 3.49 months | 5.56 months |
| Average staffing | 0.69 | 1.47 |

The earlier estimate used an assumed project size of 1.0 KLOC. The updated estimate uses the measured source-code size from the current repository.

## 7. Limitations and Assumptions

1. Organic development mode is an assumed classification and should be reviewed against the project's characteristics.
2. The source measurement includes individual implementation modules as well as the shared application.
3. Some individual modules duplicate functionality available in the shared application.
4. Source-code size is not a direct measurement of actual development effort.
5. COCOMO I is a general estimation model and is not calibrated against this team's historical productivity.
6. The estimated development time does not replace the approved three-sprint project schedule.
7. The estimates must not be interpreted as actual person-months worked by the team.

## 8. Evidence and Reproducibility

The measurement can be reproduced from the repository root using:

```powershell
python .\sprint3\kalyan\cocomo\measure_size.py
```

Supporting evidence:

- `sprint3/kalyan/cocomo/measure_size.py`
- `sprint3/kalyan/cocomo/SIZE_MEASUREMENT.txt`
- `docs/cmmi_level_2/03_project_planning/planning_evidence.md`
- `docs/cmmi_level_2/03_project_planning/project_planning.md`

## 9. Conclusion

The updated Basic COCOMO I estimation uses a measured project size of 3.224 KSLOC.

Using the Organic mode equations, the estimated effort is 8.20 person-months, the estimated development time is 5.56 months and the average staffing requirement is approximately 1.47 persons.

This provides an updated, reproducible project-size-based estimation for the Software Bug Tracking and Reporting Tool.

**Status: Updated COCOMO I calculation completed using the measured repository source-code size.**
