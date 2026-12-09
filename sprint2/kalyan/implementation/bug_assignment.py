"""UR26: Individual bug assignment implementation."""

from sprint1.kalyan.implementation.bug_reporting import is_project_member


def assign_bug(connection, project_id, bug_id, user_id, data):
    """
    UR26: assign a bug to a member of the same project.

    The assignee must be an integer user ID of a project member.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    if "assignee_id" not in data:
        return {"error": "assignee_id is required."}, 400

    assignee_id = data["assignee_id"]

    if isinstance(assignee_id, bool) or not isinstance(assignee_id, int):
        return {"error": "assignee_id must be a user ID."}, 400

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bug = connection.execute(
        "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
        (bug_id, project_id)
    ).fetchone()

    if bug is None:
        return {"error": "Bug not found in this project."}, 404

    if not is_project_member(connection, project_id, assignee_id):
        return {
            "error": "The assignee must be a member of this project."
        }, 400

    connection.execute(
        """
        UPDATE bugs
        SET assignee_id = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ? AND project_id = ?
        """,
        (assignee_id, bug_id, project_id)
    )
    connection.commit()

    return {
        "id": bug_id,
        "project_id": project_id,
        "assignee_id": assignee_id
    }, 200
