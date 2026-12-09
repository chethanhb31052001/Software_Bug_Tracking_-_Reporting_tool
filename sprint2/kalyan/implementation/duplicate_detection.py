"""UR23: Individual duplicate open bug detection implementation."""

from sprint1.kalyan.implementation.bug_reporting import create_bug

CLOSED_STATUSES = ("resolved", "closed")


def find_open_duplicate(connection, project_id, title):
    """
    Return the ID of an open bug in the project with the same title.

    The comparison ignores letter case and surrounding whitespace.
    Resolved and closed bugs are not treated as duplicates.
    Returns None when no open duplicate exists.
    """

    if not isinstance(title, str) or not title.strip():
        return None

    duplicate = connection.execute(
        """
        SELECT id FROM bugs
        WHERE project_id = ?
          AND lower(title) = lower(?)
          AND status NOT IN (?, ?)
        ORDER BY id
        LIMIT 1
        """,
        (project_id, title.strip()) + CLOSED_STATUSES
    ).fetchone()

    if duplicate is None:
        return None

    return duplicate["id"]


def create_bug_without_duplicates(connection, project_id, user_id, data):
    """
    Submit a bug report only when no open bug has the same title.

    Returns a response dictionary and HTTP status code.
    A duplicate open title returns 409 with the existing bug ID.
    """

    if isinstance(data, dict):
        duplicate_id = find_open_duplicate(
            connection, project_id, data.get("title")
        )

        if duplicate_id is not None:
            return {
                "error": "An open bug with this title already exists.",
                "duplicate_bug_id": duplicate_id
            }, 409

    return create_bug(connection, project_id, user_id, data)
