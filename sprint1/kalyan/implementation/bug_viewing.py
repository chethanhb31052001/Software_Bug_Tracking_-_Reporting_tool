"""UR20 and UR21: Individual bug listing and bug detail implementation."""

from sprint1.kalyan.implementation.bug_reporting import is_project_member


def list_project_bugs(connection, project_id, user_id):
    """
    UR20: list the bug reports that belong to a project.

    Only project members may view the list.
    Returns a response dictionary and HTTP status code.
    """

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bugs = connection.execute(
        """
        SELECT id, title, description, severity, priority, status,
               reporter_id, assignee_id, created_at, updated_at
        FROM bugs
        WHERE project_id = ?
        ORDER BY id
        """,
        (project_id,)
    ).fetchall()

    return {"bugs": [dict(bug) for bug in bugs]}, 200


def get_bug(connection, project_id, bug_id, user_id):
    """
    UR21: return the full details of one bug in a project.

    The bug must belong to the requested project.
    Returns a response dictionary and HTTP status code.
    """

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    bug = connection.execute(
        """
        SELECT id, project_id, reporter_id, assignee_id, title,
               description, reproduction_steps, expected_result,
               actual_result, environment, severity, priority,
               status, resolution, created_at, updated_at
        FROM bugs
        WHERE id = ? AND project_id = ?
        """,
        (bug_id, project_id)
    ).fetchone()

    if bug is None:
        return {"error": "Bug not found in this project."}, 404

    return dict(bug), 200
