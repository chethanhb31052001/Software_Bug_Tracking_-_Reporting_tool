
# Team Concolic Testing Report

## 1. Purpose

Concolic testing was performed to combine concrete execution of the application with symbolic constraint solving. The objective was to use an initial concrete input, identify its execution branch, and generate an alternative input to explore a different branch.

## 2. Tools used

- Python: project virtual environment
- Z3 Solver: version 5.5.0.0
- Target application: `src/bug_tracker/main.py`
- Target function: `verify_password(password, stored_hash)`

## 3. Testing approach

A manually instrumented concolic test harness was created.

The test began with the concrete input `invalid_hash`. The application executed its password-hash verification function, and the harness recorded whether the input contained the `$` separator.

Z3 then generated an alternative symbolic input satisfying the opposite separator condition. The generated input was executed through the same application function to check whether the alternative branch was reached.

## 4. Test execution

Command:

```powershell
python team_testing\concolic_testing\team_concolic_password.py
```

The execution output was saved in:

`team_testing/results/TEAM_CONCOLIC_TEST_RUN.txt`

## 5. Results

| Test stage | Input | Result |
|---|---|---|
| Initial concrete execution | `invalid_hash` | No separator; returned `False` |
| Z3-generated alternative | `$` | Separator present; returned `False` |
| Alternative concrete execution | `$` | Opposite separator branch reached |

**Result: Successful targeted concolic path flipping.**

The concrete input followed the path where the separator was absent. Z3 generated an alternative input containing the separator, and the application executed the opposite branch.

Both inputs returned `False`, which is expected because neither represents a valid stored password hash.

## 6. Evidence locations

- Concolic test harness: `team_testing/concolic_testing/team_concolic_password.py`
- Execution output: `team_testing/results/TEAM_CONCOLIC_TEST_RUN.txt`
- Application implementation: `src/bug_tracker/main.py`

## 7. Limitations

This was a targeted, manually instrumented concolic test of the separator condition in `verify_password`. It demonstrates concrete execution and symbolic path flipping for that condition. It does not establish complete concolic coverage of the application or all branches of the password verification function.

## 8. Conclusion

The targeted concolic test successfully used a concrete input and Z3-generated alternative input to reach two different separator-condition paths in the password verification function. This provides additional testing evidence alongside the team's black-box, white-box, and symbolic execution activities.
