"""UR27 and UR28: Individual assignment clearing and assigned-bug listing."""

from sprint1.kalyan.implementation.bug_reporting import is_project_member


def clear_bug_assignment(connection, project_id, bug_id, user_id, data):
    """
    UR27: clear a bug's assignment so that it can be reassigned.

    The request must send "assignee_id": null. Assigning a user is UR26
    (sprint2/kalyan/implementation/bug_assignment.py).
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    if "assignee_id" not in data:
        return {"error": "assignee_id is required."}, 400

    if data["assignee_id"] is not None:
        return {
            "error": "To clear the assignment, send assignee_id as null."
        }, 400

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bug = connection.execute(
        "SELECT id, assignee_id FROM bugs WHERE id = ? AND project_id = ?",
        (bug_id, project_id)
    ).fetchone()

    if bug is None:
        return {"error": "Bug not found in this project."}, 404

    connection.execute(
        """
        UPDATE bugs
        SET assignee_id = NULL, updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND project_id = ?
        """,
        (bug_id, project_id)
    )
    connection.commit()

    return {
        "id": bug_id,
        "project_id": project_id,
        "assignee_id": None,
        "previous_assignee_id": bug["assignee_id"]
    }, 200


def list_assigned_bugs(connection, project_id, user_id):
    """
    UR28: list the bugs in a project that are assigned to the user.

    Returns an empty list when no bugs are assigned to the user.
    Returns a response dictionary and HTTP status code.
    """

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bugs = connection.execute(
        """
        SELECT id, title, description, severity, priority, status,
               reporter_id, assignee_id, created_at, updated_at
        FROM bugs
        WHERE project_id = ? AND assignee_id = ?
        ORDER BY id
        """,
        (project_id, user_id)
    ).fetchall()

    return {"bugs": [dict(bug) for bug in bugs]}, 200
