# [Task]: T012
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# Authentication Schemas
class UserCreate(BaseModel):
    """
    Request schema for user registration.

    Implements FR-001: User registration with email and password
    """
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    """
    Request schema for user login.

    Implements FR-004: User login authentication
    """
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    """
    Response schema for authentication endpoints.

    Returns JWT token and user information after successful auth
    """
    access_token: str
    token_type: str = "bearer"
    user_id: int
    email: str


# Task Schemas
class TaskCreate(BaseModel):
    """
    Request schema for task creation.

    Implements FR-008: Task creation with title and optional description
    """
    title: str = Field(min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=2000)


class TaskUpdate(BaseModel):
    """
    Request schema for task updates.

    Implements FR-010: Task update with title and/or description
    """
    title: Optional[str] = Field(default=None, min_length=1, max_length=500)
    description: Optional[str] = Field(default=None, max_length=2000)


class TaskResponse(BaseModel):
    """
    Response schema for task operations.

    Returns complete task information including timestamps
    """
    id: int
    user_id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Enable ORM mode for SQLModel compatibility


# Error Schemas
class ErrorResponse(BaseModel):
    """
    Standard error response schema.

    Used for all error responses (400, 401, 403, 404, 429, 500)
    """
    detail: str
