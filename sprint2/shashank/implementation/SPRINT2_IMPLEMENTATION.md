# Sprint 2 implementation — Shashank

| Story | Implemented behaviour | Acceptance checks |
|---|---|---|
| UR15 — Include reproduction steps | Bug reports store reproduction steps and allow updates. | Supplied steps are retained; invalid non-text input is rejected. |
| UR16 — Include expected and actual results | Both result fields are stored separately and can be updated independently. | Both values are retained; invalid non-text values are rejected. |
| UR19 — Set bug priority | Project Manager role is required; priority is normalised and checked against `low`, `medium`, `high`, `critical`. | Supported values are accepted; unsupported values and non-manager changes are rejected. |

## Run
From the repository root:

```powershell
python -m unittest discover -s sprint2/shashank/tests -p "test_*.py" -v
```

## Scope and integration note
`bug_reporting.py` is a standard-library, in-memory reference implementation for the assigned fields. The priority vocabulary is an explicit implementation choice because the user-requirements acceptance criterion says only supported values are accepted but does not enumerate them. Confirm the team's agreed vocabulary before integrating. The service is not yet wired to the shared database, API, or project membership/authentication layer.
