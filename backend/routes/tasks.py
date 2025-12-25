# [Task]: T034, T035, T036, T037, T038
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II
# [Subagent]: agents/task-manager-agent.md

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import List, Optional
from datetime import datetime

from db import get_session
from models import Task
from schemas import TaskCreate, TaskUpdate, TaskResponse
from middleware.jwt import get_current_user_id, verify_user_ownership

router = APIRouter(prefix="/api/{user_id}/tasks", tags=["Tasks"])


@router.get("", response_model=List[TaskResponse])
async def list_tasks(
    user_id: int,
    completed: Optional[bool] = Query(default=None),
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    List all tasks for authenticated user.

    Implements:
    - FR-009: List tasks sorted by creation date
    - FR-014: Filter by user_id
    - FR-015: User isolation

    Args:
        user_id: User ID from URL path
        completed: Optional filter for completion status
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        List[TaskResponse]: List of user's tasks

    Raises:
        HTTPException: 403 if user_id mismatch
    """
    # Verify user owns these tasks (FR-015)
    await verify_user_ownership(user_id, current_user_id)

    # Build query with user_id filter (FR-014)
    query = select(Task).where(Task.user_id == user_id)

    # Apply completion filter if provided (FR-037)
    if completed is not None:
        query = query.where(Task.completed == completed)

    # Sort by creation date (newest first)
    query = query.order_by(Task.created_at.desc())

    result = await session.exec(query)
    tasks = result.all()

    return tasks


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: int,
    task_data: TaskCreate,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    Create a new task for authenticated user.

    Implements:
    - FR-008: Task creation with title and optional description
    - FR-014: Set user_id from JWT token

    Args:
        user_id: User ID from URL path
        task_data: Task creation data (title, description)
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        TaskResponse: Created task

    Raises:
        HTTPException: 403 if user_id mismatch
    """
    # Verify user owns this resource (FR-015)
    await verify_user_ownership(user_id, current_user_id)

    # Create new task
    new_task = Task(
        user_id=current_user_id,  # Use user_id from JWT (FR-014)
        title=task_data.title,
        description=task_data.description,
        completed=False
    )

    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)

    return new_task


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    Get task details by ID.

    Implements FR-015: User can only access their own tasks

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        TaskResponse: Task details

    Raises:
        HTTPException: 403 if user_id mismatch, 404 if task not found
    """
    # Verify user owns this resource
    await verify_user_ownership(user_id, current_user_id)

    # Query task with user_id filter (FR-014)
    result = await session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    )
    task = result.first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id: int,
    task_id: int,
    task_data: TaskUpdate,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    Update task title and/or description.

    Implements FR-010: Update existing tasks

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        task_data: Task update data (title, description)
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        TaskResponse: Updated task

    Raises:
        HTTPException: 403 if user_id mismatch, 404 if task not found
    """
    # Verify user owns this resource
    await verify_user_ownership(user_id, current_user_id)

    # Query task with user_id filter
    result = await session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    )
    task = result.first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update fields if provided
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description

    # Update timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    Delete task permanently.

    Implements FR-011: Permanent task deletion

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user_id: User ID from JWT token
        session: Database session

    Raises:
        HTTPException: 403 if user_id mismatch, 404 if task not found
    """
    # Verify user owns this resource
    await verify_user_ownership(user_id, current_user_id)

    # Query task with user_id filter
    result = await session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    )
    task = result.first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    await session.delete(task)
    await session.commit()

    return None


@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id: int,
    task_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    Toggle task completion status.

    Implements FR-012: Mark task as complete or incomplete

    Args:
        user_id: User ID from URL path
        task_id: Task ID
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        TaskResponse: Updated task with toggled completion

    Raises:
        HTTPException: 403 if user_id mismatch, 404 if task not found
    """
    # Verify user owns this resource
    await verify_user_ownership(user_id, current_user_id)

    # Query task with user_id filter
    result = await session.exec(
        select(Task).where(Task.id == task_id, Task.user_id == current_user_id)
    )
    task = result.first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Toggle completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return task
