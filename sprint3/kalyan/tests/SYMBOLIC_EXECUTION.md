# Sprint 3 – Symbolic Execution

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**User stories:** UR27, UR28, UR29, UR30

## 1. Introduction

Symbolic execution treats a function's inputs as symbols instead of fixed values and follows each path through the code, collecting the conditions (the **path condition**) that the inputs must satisfy to take that path. Each path condition is then solved with concrete values to produce a test input.

The path conditions below were derived from the code by following each `if` in order. They were then checked by executing them: the concolic exploration in `concolic_sprint3.py` records the decisions actually taken for each concrete input (`results/CONCOLIC_EXPLORATION_RUN.txt`), and every path condition below appears there with the same result.

**Tooling statement:** no external symbolic-execution engine or SMT solver was used. The path conditions are derived from the code, and the solving step is done by choosing concrete values, which is enough here because every predicate is a type check, a membership check or a row lookup.

## 2. Symbols

| Symbol | Meaning |
|---|---|
| D | request data |
| K | `"assignee_id" in D` |
| A | `D["assignee_id"]` |
| T | `D.get("comment_text")` |
| M(p, u) | user u is a member of project p (`is_project_member`) |
| B(p, b) | bug b exists in project p |
| n | number of rows returned by the final query |

## 3. `clear_bug_assignment(connection, p, b, u, D)` – UR27

| Path | Path condition | Output | Solved input (p, b, u, D) |
|---|---|---|---|
| CA-P1 | ¬isDict(D) | 400 "Send a JSON object." | (1, 1, 1, `[]`) |
| CA-P2 | isDict(D) ∧ ¬K | 400 "assignee_id is required." | (1, 1, 1, `{}`) |
| CA-P3 | isDict(D) ∧ K ∧ A ≠ null | 400 "send assignee_id as null" | (1, 1, 1, `{"assignee_id": 2}`) |
| CA-P4 | isDict(D) ∧ K ∧ A = null ∧ ¬M(p, u) | 403 | (1, 1, 3, `{"assignee_id": null}`) |
| CA-P5 | isDict(D) ∧ K ∧ A = null ∧ M(p, u) ∧ ¬B(p, b) | 404 | (1, 999, 1, `{"assignee_id": null}`) |
| CA-P6 | isDict(D) ∧ K ∧ A = null ∧ M(p, u) ∧ B(p, b) | 200; assignee set to null | (1, 1, 1, `{"assignee_id": null}`) |

## 4. `list_assigned_bugs(connection, p, u)` – UR28

| Path | Path condition | Output | Solved input (p, u) |
|---|---|---|---|
| LA-P1 | ¬M(p, u) | 403 | (1, 3) |
| LA-P2 | M(p, u) ∧ n = 0 | 200, empty list | (1, 2) after bug 1 is cleared |
| LA-P3 | M(p, u) ∧ n ≥ 1 | 200, the n bugs with `assignee_id = u` in project p | (1, 1) |

## 5. `add_bug_comment(connection, p, b, u, D)` – UR29

The decision on line 29 is `¬isText(T) ∨ isBlank(T)`, so its true branch has two sub-paths.

| Path | Path condition | Output | Solved input (p, b, u, D) |
|---|---|---|---|
| AC-P1 | ¬isDict(D) | 400 | (1, 1, 1, `null`) |
| AC-P2a | isDict(D) ∧ ¬isText(T) | 400 "Comment text is required." | (1, 1, 1, `{"comment_text": 42}`) |
| AC-P2b | isDict(D) ∧ isText(T) ∧ isBlank(T) | 400 "Comment text is required." | (1, 1, 1, `{"comment_text": "   "}`) |
| AC-P3 | isDict(D) ∧ isText(T) ∧ ¬isBlank(T) ∧ ¬M(p, u) | 403 | (1, 1, 3, `{"comment_text": "I can reproduce this."}`) |
| AC-P4 | … ∧ M(p, u) ∧ ¬B(p, b) | 404 | (1, 999, 1, `{"comment_text": "I can reproduce this."}`) |
| AC-P5 | … ∧ M(p, u) ∧ B(p, b) | 201; comment saved as strip(T) | (1, 1, 1, `{"comment_text": "I can reproduce this."}`) |

## 6. `list_bug_comments(connection, p, b, u)` – UR30

| Path | Path condition | Output | Solved input (p, b, u) |
|---|---|---|---|
| LC-P1 | ¬M(p, u) | 403 | (1, 1, 3) |
| LC-P2 | M(p, u) ∧ ¬B(p, b) | 404 | (1, 999, 1) |
| LC-P3 | M(p, u) ∧ B(p, b) ∧ n = 0 | 200, empty list | (1, 1, 1) |
| LC-P4 | M(p, u) ∧ B(p, b) ∧ n ≥ 1 | 200, comments in ID order | (1, 1, 1) after 3 comments |

## 7. Observations

1. **No infeasible paths:** every path condition can be satisfied, so all 16 decision paths (6 + 2 + 5 + 3) are reachable and tested.
2. **Validation before database access:** for UR27 and UR29, every path that ends with 400 is decided from D alone, before any database query, so invalid requests never touch the database.
3. **Project isolation:** B(p, b) always includes the project, so a bug ID from another project satisfies ¬B(p, b) and returns 404 (tests TC27-08, TC29-10, TC30-07).
4. **Idempotent clear:** CA-P6 places no condition on the current assignee, so clearing an already-empty assignment succeeds (TC27-02).
