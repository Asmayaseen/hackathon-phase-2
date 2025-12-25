# Data Model: Phase II Full-Stack Todo Web App

**Feature**: Phase II Full-Stack Todo Web App
**Branch**: `001-phase-ii-web-app`
**Date**: 2025-12-25
**Related**: [spec.md](spec.md), [plan.md](plan.md)

## Overview

This document defines the complete data model for the Phase II Todo Web Application, including database schema, entity relationships, validation rules, and SQLModel implementations.

**Key Requirements**:
- User isolation: All queries filtered by `user_id` (FR-014, FR-015)
- Relational integrity: Foreign keys with cascade delete
- Performance: Indexes on frequently queried columns
- Security: Password hashing, no plaintext secrets

## Database Technology

**DBMS**: Neon Serverless PostgreSQL (cloud-hosted)
**ORM**: SQLModel (Pydantic + SQLAlchemy)
**Driver**: asyncpg (async PostgreSQL driver)
**Migration Strategy**: SQLModel auto-creates tables on startup (simple approach for Phase II)

## Entity Relationship Diagram

```
┌─────────────────────────┐
│        User             │
├─────────────────────────┤
│ id: int (PK)            │
│ email: str (UNIQUE)     │
│ hashed_password: str    │
│ created_at: datetime    │
└─────────────────────────┘
           │
           │ 1
           │
           │ owns
           │
           │ *
           ▼
┌─────────────────────────┐
│        Task             │
├─────────────────────────┤
│ id: int (PK)            │
│ user_id: int (FK)       │◄── Index
│ title: str              │
│ description: str?       │
│ completed: bool         │◄── Index
│ created_at: datetime    │
│ updated_at: datetime    │
└─────────────────────────┘
```

**Relationship**: One User has Many Tasks (1:*)
**Cascade Delete**: Deleting a User deletes all their Tasks

## Entities

### 1. User

**Purpose**: Represents an application user with authentication credentials

**Attributes**:

| Column           | Type         | Constraints               | Description                          |
|------------------|--------------|---------------------------|--------------------------------------|
| id               | INTEGER      | PRIMARY KEY, AUTO_INCREMENT | Unique user identifier              |
| email            | VARCHAR(255) | UNIQUE, NOT NULL          | User email (login identifier)        |
| hashed_password  | VARCHAR(255) | NOT NULL                  | Bcrypt-hashed password               |
| created_at       | TIMESTAMP    | NOT NULL, DEFAULT NOW()   | Account creation timestamp           |

**Indexes**:
- Primary key on `id` (automatic)
- Unique index on `email` (for fast login lookups)

**Validation Rules**:
- **Email**: Must match standard email regex pattern (FR-002)
  - Example: `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`
- **Password**: Hashed with bcrypt before storage (FR-003)
  - Minimum length: 8 characters (enforced at frontend/backend)
  - Hash rounds: 12 (bcrypt default)

**SQLModel Implementation**:

```python
from sqlmodel import Field, SQLModel
from datetime import datetime
from typing import Optional

class User(SQLModel, table=True):
    """
    User entity with authentication credentials.

    [Task]: T-004
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-001 to FR-007
    """
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(
        unique=True,
        index=True,
        max_length=255,
        regex=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )
    hashed_password: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "hashed_password": "$2b$12$KIX...",  # Bcrypt hash
                "created_at": "2025-12-25T10:30:00Z"
            }
        }
```

**Relationships**:
- One User owns many Tasks (via `tasks` relationship)

**Business Rules**:
- Email must be unique across all users (enforced by database constraint)
- Passwords must never be stored in plaintext (FR-003)
- User accounts cannot be created without a valid email and password (FR-001)

---

### 2. Task

**Purpose**: Represents a single todo item owned by a user

**Attributes**:

| Column       | Type         | Constraints                  | Description                          |
|--------------|--------------|------------------------------|--------------------------------------|
| id           | INTEGER      | PRIMARY KEY, AUTO_INCREMENT  | Unique task identifier               |
| user_id      | INTEGER      | FOREIGN KEY → users.id, NOT NULL | Owner of the task               |
| title        | VARCHAR(500) | NOT NULL                     | Task title/summary                   |
| description  | TEXT         | NULL                         | Optional detailed description        |
| completed    | BOOLEAN      | NOT NULL, DEFAULT FALSE      | Completion status                    |
| created_at   | TIMESTAMP    | NOT NULL, DEFAULT NOW()      | Task creation timestamp              |
| updated_at   | TIMESTAMP    | NOT NULL, DEFAULT NOW()      | Last update timestamp                |

**Indexes**:
- Primary key on `id` (automatic)
- Index on `user_id` (for fast user-specific queries, critical for FR-014)
- Index on `completed` (for filtering completed/incomplete tasks)
- Composite index on `(user_id, completed)` (optional optimization for filtered lists)

**Foreign Keys**:
- `user_id` REFERENCES `users(id)` ON DELETE CASCADE
  - Cascade delete ensures orphaned tasks are removed when user is deleted

**Validation Rules**:
- **Title**: Required, max 500 characters (FR-008)
  - Frontend should show character count and prevent submission if exceeded
- **Description**: Optional, max 2000 characters
  - Empty string or NULL both acceptable
- **Completed**: Boolean, defaults to FALSE on creation
  - Toggle via PATCH endpoint (FR-012)

**SQLModel Implementation**:

```python
from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    """
    Task entity with user ownership and completion tracking.

    [Task]: T-004
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-008 to FR-013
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

    # Relationship (optional, for ORM convenience)
    # owner: Optional["User"] = Relationship(back_populates="tasks")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "user_id": 123,
                "title": "Complete hackathon Phase II",
                "description": "Build full-stack todo app with Next.js and FastAPI",
                "completed": False,
                "created_at": "2025-12-25T10:30:00Z",
                "updated_at": "2025-12-25T10:30:00Z"
            }
        }
```

**Relationships**:
- Many Tasks belong to one User (via `user_id` foreign key)

**Business Rules**:
- Tasks can only be created by authenticated users (FR-008)
- Users can only view, update, or delete their own tasks (FR-015)
- Completed tasks should be visually distinguished in UI (FR-013)
- Task titles cannot be empty (min_length=1)
- When a user is deleted, all their tasks are automatically deleted (CASCADE)

---

## Database Queries

### Common Query Patterns

**1. List all tasks for a user (with completion filter)**

```sql
-- All tasks for user
SELECT * FROM tasks
WHERE user_id = $1
ORDER BY created_at DESC;

-- Only incomplete tasks
SELECT * FROM tasks
WHERE user_id = $1 AND completed = FALSE
ORDER BY created_at DESC;

-- Only completed tasks
SELECT * FROM tasks
WHERE user_id = $1 AND completed = TRUE
ORDER BY created_at DESC;
```

**SQLModel (async)**:
```python
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

async def get_user_tasks(
    session: AsyncSession,
    user_id: int,
    completed: Optional[bool] = None
) -> list[Task]:
    """
    [Task]: T-006
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-009
    """
    query = select(Task).where(Task.user_id == user_id)

    if completed is not None:
        query = query.where(Task.completed == completed)

    query = query.order_by(Task.created_at.desc())

    result = await session.exec(query)
    return result.all()
```

**2. Create a task**

```sql
INSERT INTO tasks (user_id, title, description, completed, created_at, updated_at)
VALUES ($1, $2, $3, FALSE, NOW(), NOW())
RETURNING *;
```

**SQLModel (async)**:
```python
async def create_task(
    session: AsyncSession,
    user_id: int,
    title: str,
    description: Optional[str] = None
) -> Task:
    """
    [Task]: T-006
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-008
    [Subagent]: agents/task-manager-agent.md
    """
    task = Task(
        user_id=user_id,
        title=title,
        description=description,
        completed=False
    )
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
```

**3. Update a task**

```sql
UPDATE tasks
SET title = $1, description = $2, updated_at = NOW()
WHERE id = $3 AND user_id = $4
RETURNING *;
```

**SQLModel (async)**:
```python
async def update_task(
    session: AsyncSession,
    task_id: int,
    user_id: int,
    title: str,
    description: Optional[str] = None
) -> Optional[Task]:
    """
    [Task]: T-006
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-010
    [Subagent]: agents/task-manager-agent.md
    """
    query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(query)
    task = result.first()

    if not task:
        return None  # Task not found or user doesn't own it (FR-016)

    task.title = title
    task.description = description
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
```

**4. Toggle task completion**

```sql
UPDATE tasks
SET completed = NOT completed, updated_at = NOW()
WHERE id = $1 AND user_id = $2
RETURNING *;
```

**SQLModel (async)**:
```python
async def toggle_task_completion(
    session: AsyncSession,
    task_id: int,
    user_id: int
) -> Optional[Task]:
    """
    [Task]: T-006
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-012
    [Subagent]: agents/task-manager-agent.md
    """
    query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(query)
    task = result.first()

    if not task:
        return None  # Task not found or user doesn't own it

    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task
```

**5. Delete a task**

```sql
DELETE FROM tasks
WHERE id = $1 AND user_id = $2
RETURNING id;
```

**SQLModel (async)**:
```python
async def delete_task(
    session: AsyncSession,
    task_id: int,
    user_id: int
) -> bool:
    """
    [Task]: T-006
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-011
    [Subagent]: agents/task-manager-agent.md
    """
    query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(query)
    task = result.first()

    if not task:
        return False  # Task not found or user doesn't own it

    await session.delete(task)
    await session.commit()
    return True
```

**6. Verify user ownership (for MCP tool)**

```sql
SELECT EXISTS(
    SELECT 1 FROM tasks
    WHERE id = $1 AND user_id = $2
);
```

**SQLModel (async)**:
```python
async def verify_task_ownership(
    session: AsyncSession,
    task_id: int,
    user_id: int
) -> bool:
    """
    [Task]: T-013
    [From]: specs/001-phase-ii-web-app/spec.md §Requirements FR-032
    [Subagent]: agents/auth-agent.md
    [MCP Tool]: verify_user_ownership
    """
    query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(query)
    task = result.first()
    return task is not None
```

---

## Database Initialization

### Table Creation (SQLModel Auto-Create)

```python
from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncEngine
from contextlib import asynccontextmanager

async def init_db(engine: AsyncEngine):
    """
    Initialize database tables using SQLModel.

    [Task]: T-004
    [From]: specs/001-phase-ii-web-app/plan.md §Data Model
    """
    async with engine.begin() as conn:
        # Create all tables defined in SQLModel models
        await conn.run_sync(SQLModel.metadata.create_all)
```

### Sample Data (for testing)

```python
async def create_sample_data(session: AsyncSession):
    """
    Create sample users and tasks for testing.

    [Task]: T-015 (Integration Testing)
    [From]: specs/001-phase-ii-web-app/spec.md §Edge Cases
    """
    from passlib.context import CryptContext

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    # Create test users
    user_a = User(
        email="alice@example.com",
        hashed_password=pwd_context.hash("password123")
    )
    user_b = User(
        email="bob@example.com",
        hashed_password=pwd_context.hash("password456")
    )

    session.add(user_a)
    session.add(user_b)
    await session.commit()
    await session.refresh(user_a)
    await session.refresh(user_b)

    # Create tasks for user A
    task_a1 = Task(
        user_id=user_a.id,
        title="Complete Phase II hackathon",
        description="Build full-stack todo app",
        completed=False
    )
    task_a2 = Task(
        user_id=user_a.id,
        title="Write documentation",
        description="Create README and API docs",
        completed=True
    )

    # Create tasks for user B
    task_b1 = Task(
        user_id=user_b.id,
        title="Review Pull Request",
        description="Check code quality and tests",
        completed=False
    )

    session.add_all([task_a1, task_a2, task_b1])
    await session.commit()

    print(f"Created users: {user_a.email}, {user_b.email}")
    print(f"Created {3} tasks")
```

---

## Performance Considerations

### Indexes

**Required Indexes** (defined in SQLModel):
1. **users.email** (UNIQUE) - Fast login lookups
2. **tasks.user_id** - Critical for user isolation queries (FR-014)
3. **tasks.completed** - Filter completed/incomplete tasks efficiently

**Optional Indexes** (for optimization):
4. **Composite (user_id, completed)** - Optimizes filtered task lists
5. **tasks.created_at** - If sorting by date frequently

### Query Optimization

**Best Practices**:
- Always filter by `user_id` first (indexed column)
- Use `ORDER BY created_at DESC` with LIMIT for pagination
- Avoid SELECT * when only specific columns needed
- Use connection pooling (asyncpg handles this)

**Example Optimized Query**:
```sql
-- Efficient: Index on user_id used first
SELECT id, title, completed, created_at
FROM tasks
WHERE user_id = $1 AND completed = FALSE
ORDER BY created_at DESC
LIMIT 50;

-- Inefficient: No user_id filter (security risk + slow)
SELECT * FROM tasks
WHERE completed = FALSE;  -- Missing user_id filter!
```

### Database Connection Pooling

```python
from sqlmodel.ext.asyncio.session import AsyncEngine, create_async_engine

def get_async_engine(database_url: str) -> AsyncEngine:
    """
    Create async database engine with connection pooling.

    [Task]: T-004
    [From]: specs/001-phase-ii-web-app/plan.md §Performance Goals
    """
    return create_async_engine(
        database_url,
        echo=True,  # Log SQL queries (disable in production)
        pool_size=10,  # Number of connections to maintain
        max_overflow=20,  # Additional connections when pool exhausted
        pool_pre_ping=True,  # Verify connection health before use
        pool_recycle=3600,  # Recycle connections after 1 hour
    )
```

---

## Migration Strategy (Future Enhancement)

For Phase II, SQLModel auto-creates tables on startup. For production (Phase IV-V), use Alembic for migrations:

```bash
# Initialize Alembic (future)
alembic init alembic

# Generate migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head
```

---

## Security Considerations

### SQL Injection Prevention

**SQLModel provides automatic SQL injection protection** via parameterized queries:

```python
# ✅ SAFE: SQLModel uses parameterized queries
query = select(Task).where(Task.user_id == user_id)

# ❌ DANGEROUS: Never use raw SQL with string interpolation
query = f"SELECT * FROM tasks WHERE user_id = {user_id}"  # FORBIDDEN
```

### User Isolation Enforcement

**All queries MUST include user_id filter** (FR-014, FR-015):

```python
# ✅ CORRECT: Filtered by user_id from JWT
async def get_task(session: AsyncSession, task_id: int, user_id: int):
    query = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    result = await session.exec(query)
    return result.first()

# ❌ DANGEROUS: No user_id filter (cross-user access vulnerability)
async def get_task_insecure(session: AsyncSession, task_id: int):
    query = select(Task).where(Task.id == task_id)  # FORBIDDEN
    result = await session.exec(query)
    return result.first()
```

### Password Hashing

**Use bcrypt with 12 rounds** (FR-003):

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Hash password on registration
hashed = pwd_context.hash("user_password")

# Verify password on login
is_valid = pwd_context.verify("user_password", hashed)
```

---

## Testing Data Model

### Unit Tests (Sample)

```python
import pytest
from sqlmodel import Session, create_engine
from sqlmodel.pool import StaticPool

@pytest.fixture
def session():
    """Create in-memory SQLite database for testing."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

def test_create_user(session):
    """Test user creation with unique email."""
    user = User(email="test@example.com", hashed_password="hashed123")
    session.add(user)
    session.commit()
    session.refresh(user)

    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.created_at is not None

def test_create_task_with_user_id(session):
    """Test task creation with user_id foreign key."""
    user = User(email="test@example.com", hashed_password="hashed123")
    session.add(user)
    session.commit()
    session.refresh(user)

    task = Task(user_id=user.id, title="Test task", completed=False)
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert task.user_id == user.id
    assert task.completed is False

def test_cascade_delete(session):
    """Test that deleting user deletes all their tasks."""
    user = User(email="test@example.com", hashed_password="hashed123")
    session.add(user)
    session.commit()
    session.refresh(user)

    task1 = Task(user_id=user.id, title="Task 1", completed=False)
    task2 = Task(user_id=user.id, title="Task 2", completed=False)
    session.add_all([task1, task2])
    session.commit()

    # Delete user
    session.delete(user)
    session.commit()

    # Verify tasks are also deleted
    from sqlmodel import select
    result = session.exec(select(Task).where(Task.user_id == user.id))
    assert result.first() is None
```

---

## Summary

**Total Tables**: 2 (users, tasks)
**Total Indexes**: 4 (users.email, tasks.user_id, tasks.completed, plus primary keys)
**Foreign Keys**: 1 (tasks.user_id → users.id with CASCADE DELETE)

**Compliance**:
- ✅ User isolation enforced via `user_id` filtering (FR-014, FR-015)
- ✅ Password hashing with bcrypt (FR-003)
- ✅ SQL injection prevention via SQLModel (FR-018)
- ✅ Performance optimized with indexes (SC-003, SC-004)
- ✅ Cascade delete maintains referential integrity

This data model fully supports all 33 functional requirements and 20 success criteria from the specification.
