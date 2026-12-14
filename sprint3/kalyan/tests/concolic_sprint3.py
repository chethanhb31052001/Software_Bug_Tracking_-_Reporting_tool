"""
Concolic (concrete + symbolic) path exploration for Kalyan's Sprint 3
functions.

How it works
------------
1. Run a function with a concrete input while sys.settrace records which
   lines execute.
2. Turn the trace into the path: for every `if` decision reached, record
   whether its branch was taken (True) or not (False). Together these
   outcomes are the path condition of that run.
3. Flip the last decision of a not-yet-explored prefix, ask the input
   builder (a small hand-written solver for these predicates) for a
   concrete input that satisfies the new path condition, and run again.
4. Stop when every feasible path has been executed.

No external symbolic-execution engine or SMT solver is used: the
predicates in these functions are simple (type checks, membership, row
exists), so each one is solved by choosing a concrete value directly.

Run from the repository root:
    python -m sprint3.kalyan.tests.concolic_sprint3

Coverage of the generated inputs (the path recorder uses sys.settrace, as
coverage.py does, so the inputs are replayed without it to be measured):
    python -m coverage run --branch --source=sprint3.kalyan.implementation \
        -m sprint3.kalyan.tests.concolic_sprint3 --replay
    python -m coverage report -m
"""

import ast
import inspect
import sys
import textwrap

from sprint3.kalyan.implementation.assignment_tracking import (
    clear_bug_assignment,
    list_assigned_bugs
)
from sprint3.kalyan.implementation.bug_comments import (
    add_bug_comment,
    list_bug_comments
)
from sprint3.kalyan.tests.sprint3_test_database import create_test_database


def decision_lines(function):
    """Return [(if_line, (body_first, body_last), source_text)] per `if`."""

    source_lines, start = inspect.getsourcelines(function)
    tree = ast.parse(textwrap.dedent("".join(source_lines)))
    decisions = []
    for node in ast.walk(tree):
        if isinstance(node, ast.If):
            decisions.append((
                start + node.lineno - 1,
                (start + node.body[0].lineno - 1,
                 start + node.body[-1].end_lineno - 1),
                ast.unparse(node.test)
            ))
    return sorted(decisions)


def run_traced(function, arguments):
    """Run the function and return (result, path) for its own frame."""

    code = function.__code__
    executed = []

    def tracer(frame, event, _):
        if frame.f_code is code and event == "line":
            executed.append(frame.f_lineno)
        return tracer

    previous_tracer = sys.gettrace()
    sys.settrace(tracer)
    try:
        result = function(*arguments)
    finally:
        # Restore any tracer that was active before (for example a
        # coverage tool or debugger) instead of switching tracing off.
        sys.settrace(previous_tracer)

    path = []
    for if_line, (body_first, body_last), text in decision_lines(function):
        if if_line in executed:
            position = executed.index(if_line)
            # The branch is taken when the next executed line is inside the
            # `if` body (a multi-line return can start on any of its lines).
            taken = (position + 1 < len(executed)
                     and body_first <= executed[position + 1] <= body_last)
            path.append((if_line, text, taken))
    return result, path


# Input builders: given the wanted outcome (True = branch taken) of each
# decision in order, return concrete arguments that produce it. A decision
# after one whose branch is taken is never reached, so it is not needed.

def build_clear(wanted):
    data = {"assignee_id": None}
    user_id, bug_id = 1, 1
    if wanted.get(0):
        data = []
    elif wanted.get(1):
        data = {}
    elif wanted.get(2):
        data = {"assignee_id": 2}
    if wanted.get(3):
        user_id = 3
    if wanted.get(4):
        bug_id = 999
    return (1, bug_id, user_id, data)


def build_list_assigned(wanted):
    return (1, 3 if wanted.get(0) else 1)


def build_add_comment(wanted):
    data = {"comment_text": "I can reproduce this."}
    user_id, bug_id = 1, 1
    if wanted.get(0):
        data = None
    elif wanted.get(1):
        data = {"comment_text": "   "}
    if wanted.get(2):
        user_id = 3
    if wanted.get(3):
        bug_id = 999
    return (1, bug_id, user_id, data)


def build_list_comments(wanted):
    return (1, 999 if wanted.get(1) else 1, 3 if wanted.get(0) else 1)


TARGETS = (
    ("clear_bug_assignment (UR27)", clear_bug_assignment, build_clear,
     ("project_id", "bug_id", "user_id", "data")),
    ("list_assigned_bugs (UR28)", list_assigned_bugs, build_list_assigned,
     ("project_id", "user_id")),
    ("add_bug_comment (UR29)", add_bug_comment, build_add_comment,
     ("project_id", "bug_id", "user_id", "data")),
    ("list_bug_comments (UR30)", list_bug_comments, build_list_comments,
     ("project_id", "bug_id", "user_id")),
)


def explore(function, builder):
    """Explore every path; return a list of run records."""

    runs, seen_paths, queue = [], set(), [{}]
    while queue:
        wanted = queue.pop(0)
        arguments = builder(wanted)
        connection = create_test_database()
        result, path = run_traced(function, (connection,) + arguments)
        connection.close()

        key = tuple(taken for _, _, taken in path)
        if key in seen_paths:
            continue
        seen_paths.add(key)
        runs.append({"input": arguments, "path": path, "result": result})

        # Negate each decision in turn, keeping the decisions before it.
        for index in range(len(path)):
            prefix = {i: path[i][2] for i in range(index)}
            prefix[index] = not path[index][2]
            flipped = tuple(prefix[i] for i in range(index + 1))
            if not any(seen[:index + 1] == flipped for seen in seen_paths):
                queue.append(prefix)
    return runs


def report():
    lines, total = [], 0
    for name, function, builder, names in TARGETS:
        runs = explore(function, builder)
        total += len(runs)
        lines.append("=" * 72)
        lines.append(f"{name}: {len(runs)} paths explored, "
                     f"{len(decision_lines(function))} decisions")
        lines.append("=" * 72)
        for number, run in enumerate(runs, 1):
            arguments = ", ".join(
                f"{n}={v!r}" for n, v in zip(names, run["input"])
            )
            lines.append(f"Run {number}: {arguments}")
            for if_line, text, taken in run["path"]:
                condition = text if taken else f"not ({text})"
                lines.append(f"    line {if_line}: {condition}")
            response, status_code = run["result"]
            if "bugs" in response:
                response = {"bugs (ids)": [b["id"] for b in response["bugs"]]}
            lines.append(f"    result: HTTP {status_code} {response}")
        lines.append("")
    lines.append(f"TOTAL: {total} feasible paths explored across "
                 f"{len(TARGETS)} functions.")
    return "\n".join(lines)


def replay_inputs():
    """Run every generated input again without the path recorder."""

    inputs = [
        (function, run["input"])
        for _, function, builder, _ in TARGETS
        for run in explore(function, builder)
    ]
    for function, arguments in inputs:
        connection = create_test_database()
        function(connection, *arguments)
        connection.close()
    return len(inputs)


if __name__ == "__main__":
    if "--replay" in sys.argv:
        print(f"{replay_inputs()} concolic inputs replayed")
    else:
        print(report())
