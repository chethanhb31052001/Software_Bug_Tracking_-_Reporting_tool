"""Sprint 1 implementation for UR02, UR08 and UR11.

This is a self-contained, in-memory reference implementation. It deliberately
uses the Python standard library so the assigned stories can be executed and
tested without installing third-party packages. It is not yet wired to the
team application's persistence layer or API.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import secrets
from typing import Dict, Set


class ValidationError(ValueError):
    """Raised when input does not satisfy a user-story acceptance criterion."""


class AuthenticationError(PermissionError):
    """Raised when sign-in credentials are invalid."""


class AccessDenied(PermissionError):
    """Raised when a user lacks project permissions."""


class NotFoundError(LookupError):
    """Raised when a user or project does not exist."""


class ConflictError(ValueError):
    """Raised when an operation would create a duplicate membership."""


@dataclass(frozen=True)
class User:
    user_id: str
    email: str
    password_hash: str
    password_salt: str


@dataclass
class Project:
    project_id: str
    name: str
    creator_id: str
    member_ids: Set[str] = field(default_factory=set)


class AuthService:
    """Small authentication service implementing UR02 sign-in."""
    ITERATIONS = 240_000

    def __init__(self, token_lifetime: timedelta = timedelta(hours=1)):
        self._users_by_email: Dict[str, User] = {}
        self._tokens: Dict[str, tuple[str, datetime]] = {}
        self._token_lifetime = token_lifetime

    @staticmethod
    def _normalise_email(email: str) -> str:
        if not isinstance(email, str) or not email.strip() or '@' not in email:
            raise ValidationError('A valid email address is required.')
        return email.strip().lower()

    @classmethod
    def _hash_password(cls, password: str, salt: bytes) -> bytes:
        return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, cls.ITERATIONS)

    def add_registered_user(self, user_id: str, email: str, password: str) -> User:
        """Seed an already-registered account (registration is another story)."""
        email = self._normalise_email(email)
        if not isinstance(password, str) or len(password) < 8:
            raise ValidationError('Password must contain at least 8 characters.')
        if email in self._users_by_email:
            raise ConflictError('An account with this email already exists.')
        salt = secrets.token_bytes(16)
        user = User(user_id, email, self._hash_password(password, salt).hex(), salt.hex())
        self._users_by_email[email] = user
        return user

    def sign_in(self, email: str, password: str) -> str:
        email = self._normalise_email(email)
        user = self._users_by_email.get(email)
        if user is None or not isinstance(password, str):
            raise AuthenticationError('Invalid email or password.')
        candidate = self._hash_password(password, bytes.fromhex(user.password_salt)).hex()
        if not hmac.compare_digest(candidate, user.password_hash):
            raise AuthenticationError('Invalid email or password.')
        token = secrets.token_urlsafe(32)
        self._tokens[token] = (user.user_id, datetime.now(timezone.utc) + self._token_lifetime)
        return token

    def user_for_token(self, token: str) -> str:
        record = self._tokens.get(token)
        if record is None:
            raise AuthenticationError('Unknown access token.')
        user_id, expires_at = record
        if datetime.now(timezone.utc) >= expires_at:
            del self._tokens[token]
            raise AuthenticationError('Access token has expired.')
        return user_id


class ProjectService:
    """Project retrieval and creator-managed membership (UR08 and UR11)."""
    def __init__(self, auth: AuthService):
        self.auth = auth
        self.users: Dict[str, User] = {}
        self.projects: Dict[str, Project] = {}

    def register_known_user(self, user: User) -> None:
        self.users[user.user_id] = user

    def create_project(self, project_id: str, name: str, creator_id: str) -> Project:
        if not name or not name.strip():
            raise ValidationError('Project name is required.')
        if project_id in self.projects:
            raise ConflictError('Project already exists.')
        if creator_id not in self.users:
            raise NotFoundError('Project creator does not exist.')
        project = Project(project_id, name.strip(), creator_id, {creator_id})
        self.projects[project_id] = project
        return project

    def view_project(self, token: str, project_id: str) -> dict:
        user_id = self.auth.user_for_token(token)
        project = self.projects.get(project_id)
        if project is None:
            raise NotFoundError('Project does not exist.')
        if user_id not in project.member_ids:
            raise AccessDenied('Only project members can view project details.')
        return {'project_id': project.project_id, 'name': project.name,
                'creator_id': project.creator_id,
                'member_ids': sorted(project.member_ids)}

    def add_project_member(self, token: str, project_id: str, new_member_id: str) -> Project:
        actor_id = self.auth.user_for_token(token)
        project = self.projects.get(project_id)
        if project is None:
            raise NotFoundError('Project does not exist.')
        if actor_id != project.creator_id:
            raise AccessDenied('Only the project creator/manager can add members.')
        if new_member_id not in self.users:
            raise NotFoundError('The user to add does not exist.')
        if new_member_id in project.member_ids:
            raise ConflictError('User is already a project member.')
        project.member_ids.add(new_member_id)
        return project
