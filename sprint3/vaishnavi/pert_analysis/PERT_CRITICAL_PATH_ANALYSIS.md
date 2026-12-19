# Sprint 3 – Final PERT Network Diagram and Critical Path Analysis

## Project Information

- **Project:** Software Bug Tracking and Reporting Tool
- **Module:** CO7095 – Software Measurement and QA
- **Contributor:** Vaishnavi Morsu
- **Task:** S3-10 – Update PERT Network Diagram and Critical Path for Final Project Scope
- **Issue:** #60
- **Estimation Reference:** Shashank M R
- **Scope:** Sprints 1, 2 and 3

## 1. Objective

The objective of this task is to represent the final project scope through an updated PERT network diagram, identify activity dependencies, calculate earliest and latest activity timings, and determine the critical path.

The analysis follows the activity estimates documented in Shashank's COCOMO I and PERT Calculations report.

## 2. PERT Calculation

Expected Time (TE) = (O + 4M + P) / 6

Variance = ((P − O) / 6)²

Where:

- O = Optimistic duration
- M = Most likely duration
- P = Pessimistic duration
- TE = Expected duration in working days

## 3. Activity Estimation and Dependencies

| ID | Activity | Predecessor | O | M | P | Expected Time | Variance |
|---|---|---|---:|---:|---:|---:|---:|
| A | Confirm scope and requirements | None | 1 | 2 | 3 | 2.00 | 0.11 |
| B | Design data model and application structure | A | 1 | 2 | 4 | 2.17 | 0.25 |
| C | Implement authentication and project access | B | 2 | 4 | 6 | 4.00 | 0.44 |
| D | Implement bug reporting and priority fields | B | 2 | 4 | 7 | 4.17 | 0.69 |
| E | Integrate modules and validate interfaces | C, D | 1 | 3 | 5 | 3.00 | 0.44 |
| F | System testing and defect fixing | E | 2 | 4 | 7 | 4.17 | 0.69 |
| G | Prepare project evidence and final review | F | 1 | 2 | 3 | 2.00 | 0.11 |

## 4. PERT Network Diagram

![Final Project PERT Network Diagram](PERT_NETWORK_DIAGRAM.png)

Red represents critical activities, while blue represents the non-critical activity.

Activities C and D can proceed in parallel after activity B. Activity E can begin only after both activities are completed.

## 5. Forward and Backward Pass Analysis

The forward pass calculates the earliest start and finish times. The backward pass calculates the latest start and finish times without delaying project completion.

- Earliest Finish (EF) = ES + TE
- Latest Start (LS) = LF − TE
- Total Float = LS − ES

| Activity | Duration | ES | EF | LS | LF | Float | Critical |
|---|---:|---:|---:|---:|---:|---:|---|
| A | 2.00 | 0.00 | 2.00 | 0.00 | 2.00 | 0.00 | Yes |
| B | 2.17 | 2.00 | 4.17 | 2.00 | 4.17 | 0.00 | Yes |
| C | 4.00 | 4.17 | 8.17 | 4.34 | 8.34 | 0.17 | No |
| D | 4.17 | 4.17 | 8.34 | 4.17 | 8.34 | 0.00 | Yes |
| E | 3.00 | 8.34 | 11.34 | 8.34 | 11.34 | 0.00 | Yes |
| F | 4.17 | 11.34 | 15.51 | 11.34 | 15.51 | 0.00 | Yes |
| G | 2.00 | 15.51 | 17.51 | 15.51 | 17.51 | 0.00 | Yes |

## 6. Critical Path Calculation

### Path 1 – Non-Critical Path

A → B → C → E → F → G

Total Duration = 2.00 + 2.17 + 4.00 + 3.00 + 4.17 + 2.00

**Total Duration: 17.34 working days**

### Path 2 – Critical Path

A → B → D → E → F → G

Total Duration = 2.00 + 2.17 + 4.17 + 3.00 + 4.17 + 2.00

**Total Duration: 17.51 working days**

## 7. Final Critical Path Results

| Measurement | Result |
|---|---|
| Total activities | 7 |
| Critical activities | 6 |
| Non-critical activities | 1 |
| Critical path | A → B → D → E → F → G |
| Expected project duration | 17.51 working days |
| Non-critical activity | C |
| Available float for C | 0.17 working days |

## 8. Sprint-Wise Project Scope

The following mapping represents the three sprints within the simplified project-level PERT network.

| Sprint | Activities Covered | PERT Activities |
|---|---|---|
| Sprint 1 | Requirements identification, planning, database design, authentication and initial implementation | A, B, C, D |
| Sprint 2 | Additional feature implementation, bug management, integration and testing | D, E, F |
| Sprint 3 | Security improvements, input validation, project isolation, regression testing and final documentation | C, E, F, G |

### Sprint 3 Individual User Stories

- UR36 – Require authentication for protected actions.
- UR38 – Validate API input.
- UR39 – Keep project records separate.

These requirements are mapped to authentication, integration, validation and testing activities within the final project network.

## 9. Critical Path Analysis

The critical path consists of activities A, B, D, E, F and G. These activities have zero total float and directly influence the expected project completion time.

Activity D has a longer expected duration than activity C. Therefore, bug reporting and priority implementation determine when module integration can begin.

Activity C has approximately 0.17 working days of available float, providing limited scheduling flexibility.

## 10. Assumptions and Limitations

- Activity durations are based on Shashank's PERT estimates.
- All durations are measured in working days.
- Activities C and D are assumed to proceed in parallel, subject to resource availability.
- The sprint-wise activity mapping is proposed because separate sprint-level durations are not provided.
- The expected duration represents a planning estimate rather than actual project completion time.
- Rounded activity durations produce 17.51 days, consistent with Shashank's report. Using unrounded values produces 17.50 days.
- The activity estimates and sprint mapping remain subject to team validation.

## 11. Supporting Evidence

- [Final PERT Network Diagram](PERT_NETWORK_DIAGRAM.png)
- [Sprint 3 Implementation Evidence](../implementation/)
- [Sprint 3 Testing Evidence](../tests/)
- [Sprint 3 Test Results](../results/)
- [Assigned GitHub Task – Issue #60](https://github.com/chethanhb31052001/Software_Bug_Tracking_-_Reporting_tool/issues/60)

## 12. Conclusion

The final PERT network analysis identifies A–B–D–E–F–G as the critical path, with an expected duration of approximately 17.51 working days using the rounded estimates.

The analysis supports project scheduling, dependency management and monitoring of critical activities. It incorporates a proposed mapping of Sprint 3 implementation, integration, testing and final documentation into the existing project-level network.
