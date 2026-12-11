
# Sprint 2 – PERT Diagram and Critical Path Analysis

**Contributor:** Vaishnavi Morsu
**GitHub Username:** morsu2004
**Project:** Software Bug Tracking and Reporting Tool
**Sprint:** Sprint 2

## Objective

The PERT diagram supports project scheduling by identifying
activity dependencies, estimated durations and the critical path.

## Activity Estimation

| ID | Activity | Expected Duration | Predecessor |
|---|---|---|---|
| A | Confirm scope and requirements | 2.00 days | Start |
| B | Design data model and application structure | 2.17 days | A |
| C | Implement authentication and project access | 4.00 days | B |
| D | Implement bug reporting and priority fields | 4.17 days | B |
| E | Integrate modules and validate interfaces | 3.00 days | C, D |
| F | Execute system tests and fix defects | 4.17 days | E |
| G | Prepare evidence and final review | 2.00 days | F |

## Critical Path

Start → A → B → D → E → F → G → Finish

## PERT Results

- Expected project duration: 17.50 days
- Activity C float: 0.17 days
- Total activities: 7
- Critical activities: 6
- Non-critical activities: 1

## Individual Contribution

Prepared the PERT network diagram, documented activity
dependencies, identified the critical path and presented
the expected project duration to support project planning.

## Supporting Evidence

- [PERT Diagram](./PERT%20DIAGRAM.docx)

## Conclusion

The PERT diagram helps the team identify critical activities,
understand task dependencies and manage potential scheduling delays.

The durations represent planning estimates rather than
actual recorded completion times.
