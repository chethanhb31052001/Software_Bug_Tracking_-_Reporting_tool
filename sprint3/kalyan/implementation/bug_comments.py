"""UR29 and UR30: Individual bug comment implementation."""

from sprint1.kalyan.implementation.bug_reporting import is_project_member


def _find_bug(connection, project_id, bug_id):
    """Return the bug row when it exists in the project, otherwise None."""

    return connection.execute(
        "SELECT id FROM bugs WHERE id = ? AND project_id = ?",
        (bug_id, project_id)
    ).fetchone()


def add_bug_comment(connection, project_id, bug_id, user_id, data):
    """
    UR29: add a comment to a bug so that investigation notes can be shared.

    The comment text must be non-empty text after surrounding spaces are
    removed. Only project members may comment on a bug in that project.
    Returns a response dictionary and HTTP status code.
    """

    if not isinstance(data, dict):
        return {"error": "Send a JSON object."}, 400

    comment_text = data.get("comment_text")

    if not isinstance(comment_text, str) or not comment_text.strip():
        return {"error": "Comment text is required."}, 400

    comment_text = comment_text.strip()

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    if _find_bug(connection, project_id, bug_id) is None:
        return {"error": "Bug not found in this project."}, 404

    cursor = connection.execute(
        """
        INSERT INTO bug_comments (bug_id, user_id, comment_text)
        VALUES (?, ?, ?)
        """,
        (bug_id, user_id, comment_text)
    )
    connection.commit()

    return {
        "id": cursor.lastrowid,
        "bug_id": bug_id,
        "user_id": user_id,
        "comment_text": comment_text
    }, 201


def list_bug_comments(connection, project_id, bug_id, user_id):
    """
    UR30: list the comments on a bug, oldest first.

    Returns an empty list when the bug has no comments.
    Returns a response dictionary and HTTP status code.
    """

    if not is_project_member(connection, project_id, user_id):
        return {"error": "You are not a member of this project."}, 403

    if _find_bug(connection, project_id, bug_id) is None:
        return {"error": "Bug not found in this project."}, 404

    comments = connection.execute(
        """
        SELECT id, bug_id, user_id, comment_text, created_at
        FROM bug_comments
        WHERE bug_id = ?
        ORDER BY id
        """,
        (bug_id,)
    ).fetchall()

    return {"comments": [dict(comment) for comment in comments]}, 200
