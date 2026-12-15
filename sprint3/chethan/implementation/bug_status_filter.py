
VALID_BUG_STATUSES = {
    "new",
    "in_progress",
    "resolved",
    "closed"
}


def filter_bugs_by_status(connection, project_id, status):
    """
    Filter project bugs by status.

    Individual Sprint 3 implementation by Chethan.
    A valid status returns matching project bugs.
    An invalid status is rejected.
    Returns a response dictionary and HTTP status code.
    """

    if status not in VALID_BUG_STATUSES:
        return {"error": "Invalid status filter."}, 400

    bugs = connection.execute(
        """
        SELECT id, title, description, severity, priority, status,
               reporter_id, assignee_id, created_at, updated_at
        FROM bugs
        WHERE project_id = ? AND status = ?
        ORDER BY id
        """,
        (project_id, status)
    ).fetchall()

    return {
        "bugs": [dict(bug) for bug in bugs]
    }, 200
