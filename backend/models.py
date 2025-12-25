# [Task]: T009
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II

from sqlmodel import Field, SQLModel
from datetime import datetime
from typing import Optional

class User(SQLModel, table=True):
    """
    User entity with authentication credentials.

    Implements FR-001 to FR-007: User registration, email validation, password hashing
    """
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    hashed_password: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Task(SQLModel, table=True):
    """
    Task entity with user ownership and completion tracking.

    Implements FR-008 to FR-013: Task CRUD operations with user isolation
    [Subagent]: agents/task-manager-agent.md
    """
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    title: str = Field(min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=2000)
    completed: bool = Field(default=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
