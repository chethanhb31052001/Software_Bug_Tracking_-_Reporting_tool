# Sprint 3 – Concolic Testing

**Module:** CO7095 Software Measurement and QA
**Contributor:** Kalyan
**Sprint:** Sprint 3 (GitHub milestone due 3 January 2027)
**Related issue:** S3-12 Test Assigned User Stories (#62)
**User stories:** UR27, UR28, UR29, UR30

## 1. Introduction

Concolic testing combines **conc**rete execution with symb**olic** path conditions. A function is run with a concrete input, the branch decisions taken on that run are recorded as its path condition, one decision is negated, a new concrete input satisfying the new condition is chosen, and the process repeats until every feasible path has been executed.

## 2. Implementation

The exploration is automated in `sprint3/kalyan/tests/concolic_sprint3.py`:

1. **Concrete run with path recording:** each function runs with Python's `sys.settrace` recording the executed lines. The `if` statements are found from the source with the `ast` module. A decision counts as **taken** when the line executed after it lies inside its `if` body.
2. **Path condition:** the ordered list of decisions and their outcomes, for example `line 15: not (not isinstance(data, dict))`, `line 18: 'assignee_id' not in data`.
3. **Negation:** for each decision on the path, a new target is made from the decisions before it plus the negated decision. Targets whose prefix has already been explored are skipped.
4. **Solving:** an input builder for each function chooses a concrete input that satisfies the target (for example `data = []` to make "not an object" true, `user_id = 3` for "not a member", `bug_id = 999` for "bug not found").
5. **Stop:** the exploration ends when no new targets remain.

**Tooling statement:** this is a small purpose-written concolic explorer. It does not use an SMT solver; the solving step is a direct choice of values, which is sufficient for these predicates. It restores any previously active tracer after each run, so it does not interfere with coverage tools or debuggers.

## 3. Exploration Results

Run on 14 December 2026: `python -m sprint3.kalyan.tests.concolic_sprint3`. Full output: `results/CONCOLIC_EXPLORATION_RUN.txt`.

| Function | Decisions | Seed input (run 1) | Paths explored | Results reached |
|---|---:|---|---:|---|
| `clear_bug_assignment` (UR27) | 5 | `p=1, b=1, u=1, D={"assignee_id": null}` | 6 | 200, 400 ×3, 403, 404 |
| `list_assigned_bugs` (UR28) | 1 | `p=1, u=1` | 2 | 200, 403 |
| `add_bug_comment` (UR29) | 4 | `p=1, b=1, u=1, D={"comment_text": "I can reproduce this."}` | 5 | 201, 400 ×2, 403, 404 |
| `list_bug_comments` (UR30) | 2 | `p=1, b=1, u=1` | 3 | 200, 403, 404 |
| **Total** | **12** | | **16** | |

### Example: UR27 iterations

| Run | Concrete input | Recorded path condition | Negated next | Result |
|---|---|---|---|---|
| 1 | `D={"assignee_id": null}, u=1, b=1` | ¬(not dict), ¬(key missing), ¬(not null), ¬(not member), ¬(bug missing) | each decision in turn | 200 |
| 2 | `D=[]` | not dict | – | 400 |
| 3 | `D={}` | ¬(not dict), key missing | – | 400 |
| 4 | `D={"assignee_id": 2}` | ¬(not dict), ¬(key missing), not null | – | 400 |
| 5 | `u=3` | …, not member | – | 403 |
| 6 | `b=999` | …, ¬(not member), bug missing | – | 404 |

Every explored path matches the path condition and output derived in `SYMBOLIC_EXECUTION.md`.

## 4. Automated Check and Coverage

`test_concolic_sprint3.py` (2 tests) runs the exploration and checks that the set of explored paths, with their HTTP results, equals the set expected from the path conditions, and that 16 paths are found in total. Both tests pass.

The 16 generated inputs, replayed with coverage measurement (`python -m coverage run --branch --source=sprint3.kalyan.implementation -m sprint3.kalyan.tests.concolic_sprint3 --replay`), reach **45/45 statements (100%)** and **24/24 branches (100%)** (`results/COVERAGE_BY_TECHNIQUE.txt`).

## 5. Issue Found During Concolic Testing

While building the explorer, the first version marked line 21 of `clear_bug_assignment` as "not taken" for the input `{"assignee_id": 2}`, although the function returned the line-22 error. The cause was in the explorer, not the implementation: the `return` on lines 22–24 spans several lines, and Python reported line 23 first. The explorer now treats any line inside the `if` body as "taken". A second problem was that the first version switched tracing off completely after each run, which also stopped coverage measurement; it now restores the previous tracer. Neither issue affected the implementation code.
