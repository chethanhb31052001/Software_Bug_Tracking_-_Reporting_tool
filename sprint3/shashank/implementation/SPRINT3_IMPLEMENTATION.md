# Shashank — Sprint 3 Implementation (UR31, UR34, UR40)

| Story | Implementation | Main API |
|---|---|---|
| UR31 | Search bug title and description text within a project | `GET /projects/<project_id>/bugs/search?q=...` |
| UR34 | Project bug totals and complete status/severity breakdowns | `GET /projects/<project_id>/reports/summary` |
| UR40 | Administrator-only account listing, creation, role updates and deactivation | `/admin/users` |

Detailed design and acceptance evidence are documented in the individual UR31, UR34 and UR40 files in this directory. Automated acceptance tests are in `sprint3/shashank/tests/test_sprint3_shashank.py`.
