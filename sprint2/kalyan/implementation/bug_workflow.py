"""UR24 and UR25: Individual bug status workflow and history implementation."""

from sprint1.kalyan.implementation.bug_reporting import is_project_member

STATUSES = ("new", "in_progress", "resolved", "closed")


def update_bug_status(connection, project_id, bug_id, user_id, data):
    """
    UR24: change the status of a bug.
    UR25: record the change in bug_status_history.

    A history row is added only when the status actually changes.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    status = data.get("status")

    if status not in STATUSES:
        return {
            "error": "Status must be new, in_progress, resolved, or closed."
        }, 400

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bug = connection.execute(
        "SELECT id, status FROM bugs WHERE id = ? AND project_id = ?",
        (bug_id, project_id)
    ).fetchone()

    if bug is None:
        return {"error": "Bug not found in this project."}, 404

    old_status = bug["status"]

    connection.execute(
        """
        UPDATE bugs
        SET status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND project_id = ?
        """,
        (status, bug_id, project_id)
    )

    history_recorded = old_status != status

    if history_recorded:
        connection.execute(
            """
            INSERT INTO bug_status_history
                (bug_id, changed_by, old_status, new_status)
            VALUES (?, ?, ?, ?)
            """,
            (bug_id, user_id, old_status, status)
        )

    connection.commit()

    return {
        "id": bug_id,
        "project_id": project_id,
        "old_status": old_status,
        "status": status,
        "history_recorded": history_recorded
    }, 200


def get_status_history(connection, bug_id):
    """UR25: return the recorded status changes for a bug in order."""

    rows = connection.execute(
        """
        SELECT bug_id, changed_by, old_status, new_status, changed_at
        FROM bug_status_history
        WHERE bug_id = ?
        ORDER BY id
        """,
        (bug_id,)
    ).fetchall()

    return [dict(row) for row in rows]
