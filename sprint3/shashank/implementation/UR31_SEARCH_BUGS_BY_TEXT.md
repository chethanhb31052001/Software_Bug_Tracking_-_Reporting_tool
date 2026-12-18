# UR31 — Search Bugs by Text

## Requirement
As a project member, search bug titles and descriptions to find relevant reports. The acceptance criterion is that the search returns bugs matching the supplied text.

## Implementation
The Flask API exposes `GET /projects/<project_id>/bugs/search?q=<text>`. The handler validates the optional status, severity and priority filters, authenticates the bearer token, confirms project membership, and searches only records belonging to the requested project. Text matching checks both `title` and `description`, is case-insensitive for ordinary text, and treats user input literally rather than interpreting `%` or `_` as SQL `LIKE` wildcards. An empty `q` leaves the text condition out, so the endpoint returns the project's bugs (and any supplied filters still apply).

## Security and validation
- Authentication is required.
- A caller must be a member of the requested project.
- SQL values are parameterised.
- Unsupported status, severity or priority filters return HTTP 400.

## Acceptance evidence
Automated tests cover title matching, description matching, case-insensitive matching, literal wildcard handling, and unauthenticated access rejection. See `sprint3/shashank/tests/test_sprint3_shashank.py`.
