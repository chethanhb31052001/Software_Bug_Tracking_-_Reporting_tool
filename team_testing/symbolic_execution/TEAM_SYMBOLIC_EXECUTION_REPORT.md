# Team Symbolic Execution Testing Report

## 1. Purpose

Symbolic execution was performed to examine the behaviour of selected application functions using symbolic inputs and path constraints. The objective was to explore possible input conditions and verify specified postconditions.

## 2. Tool used

- Tool: CrossHair
- Version: 0.0.118
- Constraint solver: Z3
- Target application: `src/bug_tracker/main.py`

## 3. Functions examined

The symbolic analysis used two wrapper specifications targeting:

- `verify_password(password, stored_hash)` with malformed stored-hash inputs that should return `False`.

The specifications are located in:

`team_testing/symbolic_execution/test_symbolic_password.py`

## 4. Execution

Command used:

```powershell
crosshair check --verbose team_testing\symbolic_execution\test_symbolic_password.py
```

## 5. Results

The verbose CrossHair output recorded:

- Multiple symbolic input explorations.
- Six confirmed paths in the first reported path tree.
- Additional confirmed postconditions during analysis.
- Some paths reported as `UNKNOWN`.
- Some generated inputs could not satisfy the specified preconditions.

No counterexample to the confirmed postconditions was reported in the extracted output.

**Result: Partial symbolic verification.**

The `UNKNOWN` results mean that CrossHair could not complete all explored paths. Therefore, the analysis does not establish complete verification of the password verification function.

## 6. Evidence locations

- Symbolic specifications: `team_testing/symbolic_execution/test_symbolic_password.py`
- Full execution log: `team_testing/results/TEAM_SYMBOLIC_EXECUTION_RUN.txt`
- Application implementation: `src/bug_tracker/main.py`

## 7. Conclusion

CrossHair successfully performed symbolic analysis of selected malformed password-hash input conditions and confirmed multiple postconditions. However, some paths remained unresolved because of symbolic execution limitations and unsatisfied preconditions. The results provide partial symbolic verification evidence and should be interpreted alongside the team's black-box and white-box testing.