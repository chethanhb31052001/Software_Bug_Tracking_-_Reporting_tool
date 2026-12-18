&#x20;PERT Time Estimation and Critical Path Analysis



1\. Purpose and Project Scope



This document presents the PERT time estimation and critical path analysis for the Software Bug Tracking and Reporting Tool developed for CO7095 – Software Measurement and QA.



The approved project planning documentation identifies:

\- 40 user stories.

\- Three development sprints.

\- Four team members.

\- 109 planned story points.



PERT is used to estimate activity durations under uncertainty and identify the sequence of activities that determines the overall expected project duration.



The activity estimates in this document are the team's working planning estimates. They are not historical measurements of actual task durations.



2\. PERT Formula



Expected duration:



TE = (O + 4M + P) / 6



Where:

\- O = Optimistic duration.

\- M = Most likely duration.

\- P = Pessimistic duration.



All durations are measured in working days.



Variance:



Variance = ((P - O) / 6)^2



The expected duration represents the weighted average of the three estimates.



3\. Activity Estimates



| ID | Activity | Predecessor | O | M | P | Expected TE | Variance |

|---|---|---|---:|---:|---:|---:|---:|

| A | Confirm project scope and requirements | None | 1 | 2 | 3 | 2.00 | 0.11 |

| B | Design data model and application structure | A | 1 | 2 | 4 | 2.17 | 0.25 |

| C | Implement authentication and project access | B | 2 | 4 | 6 | 4.00 | 0.44 |

| D | Implement bug reporting and priority fields | B | 2 | 4 | 7 | 4.17 | 0.69 |

| E | Integrate modules and validate interfaces | C, D | 1 | 3 | 5 | 3.00 | 0.44 |

| F | Execute system testing and fix defects | E | 2 | 4 | 7 | 4.17 | 0.69 |

| G | Prepare project evidence and final review | F | 1 | 2 | 3 | 2.00 | 0.11 |



Example calculation: Activity D



O = 2, M = 4, P = 7



TE = (2 + 4(4) + 7) / 6



TE = 25 / 6



TE = 4.17 working days



Variance = ((7 - 2) / 6)^2



Variance = 0.69 working days squared.



4\. PERT Network and Dependencies



The proposed activity network is:



Start → A → B → (C and D in parallel) → E → F → G → Finish.



The dependencies are:

\- B begins after A.

\- C and D begin after B.

\- E begins after both C and D.

\- F begins after E.

\- G begins after F.



Activities C and D can proceed in parallel, subject to resource availability.



5\. Critical Path Calculation



Path 1: A – B – C – E – F – G



= 2.00 + 2.17 + 4.00 + 3.00 + 4.17 + 2.00



= 17.34 working days.



Path 2: A – B – D – E – F – G



= 2.00 + 2.17 + 4.17 + 3.00 + 4.17 + 2.00



= 17.51 working days.



Critical Path



The longest expected path is:



A → B → D → E → F → G



Expected project duration:



17.51 working days.



Activity C has approximately 0.17 working days of float compared with activity D.



6\. Interpretation of Results



The critical path identifies the activities that directly determine the expected project completion time under the proposed network.



A delay in any critical-path activity may delay the overall project schedule unless corrective action is taken.



Activities C and D can be performed in parallel, but activity D has the longer expected duration and therefore determines when integration can begin.



The calculated duration is a PERT planning estimate. It is not a statement of actual project completion time or a replacement for the approved sprint calendar.



7\. Assumptions and Limitations



1\. The seven activities represent a simplified project-level planning network.

2\. The O, M and P values are working estimates rather than recorded historical durations.

3\. The dependencies are proposed and should be checked against the actual development sequence.

4\. Resource constraints may prevent activities C and D from being completed fully in parallel.

5\. The calculation assumes that activity durations are expressed in working days.

6\. Actual start and completion dates should be recorded separately for comparison.

7\. The PERT duration should not be interpreted as the actual duration of the three-sprint project.



8\. Evidence and Validation



The project planning basis is documented in:



\- `docs/cmmi\_level\_2/03\_project\_planning/planning\_evidence.md`

\- `docs/cmmi\_level\_2/03\_project\_planning/project\_planning.md`



The team should retain the activity estimates, dependency decisions and any subsequent revisions as supporting PERT evidence.



The PERT network should be updated if the team changes the activity sequence or duration estimates.



9\. Conclusion



The PERT analysis identifies the critical path as A–B–D–E–F–G, with an expected duration of approximately 17.51 working days.



The results provide a structured approach to understanding activity dependencies, estimating schedule uncertainty and identifying activities requiring close monitoring.



Status: PERT working estimate and critical-path calculation completed.

