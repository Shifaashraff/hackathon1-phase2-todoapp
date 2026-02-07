from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from datetime import datetime
from typing import List

from app.database import get_session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate, TaskRead, TaskListResponse
from app.dependencies import verify_user_access
from app.middleware.auth import get_current_user_id

router = APIRouter(tags=["tasks"])


# US1: List User Tasks (P1)
@router.get(
    "/{user_id}/tasks",
    response_model=TaskListResponse,
    summary="List all tasks for user",
    responses={
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot access other user's tasks"},
    }
)
async def list_tasks(
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    List all tasks for the authenticated user.

    - **user_id**: User ID (must match authenticated user)
    - Returns list of all tasks belonging to the user
    """
    statement = select(Task).where(Task.user_id == user_id)
    result = await session.execute(statement)
    tasks = result.scalars().all()

    return TaskListResponse(
        tasks=[TaskRead.model_validate(task) for task in tasks],
        total=len(tasks)
    )


# US2: Create New Task (P1)
@router.post(
    "/{user_id}/tasks",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    responses={
        400: {"description": "Invalid request data"},
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot create tasks for other users"},
    }
)
async def create_task(
    task_data: TaskCreate,
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    Create a new task for the authenticated user.

    - **user_id**: User ID (must match authenticated user)
    - **title**: Task title (required, 1-255 characters)
    - Returns the created task
    """
    task = Task(
        title=task_data.title,
        user_id=user_id,
        completed=False,
    )

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return TaskRead.model_validate(task)


# US6: Get Single Task (P3)
@router.get(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskRead,
    summary="Get a single task",
    responses={
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot access other user's tasks"},
        404: {"description": "Task not found"},
    }
)
async def get_task(
    task_id: UUID,
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    Get a single task by ID.

    - **user_id**: User ID (must match authenticated user)
    - **task_id**: Task ID to retrieve
    - Returns the task if found and owned by user
    """
    task = await session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access other user's tasks"
        )

    return TaskRead.model_validate(task)


# US3: Update Existing Task (P2)
@router.put(
    "/{user_id}/tasks/{task_id}",
    response_model=TaskRead,
    summary="Update a task",
    responses={
        400: {"description": "Invalid request data"},
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot modify other user's tasks"},
        404: {"description": "Task not found"},
    }
)
async def update_task(
    task_id: UUID,
    task_data: TaskUpdate,
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    Update an existing task.

    - **user_id**: User ID (must match authenticated user)
    - **task_id**: Task ID to update
    - **title**: New title (optional)
    - **completed**: New completion status (optional)
    - Returns the updated task
    """
    task = await session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot modify other user's tasks"
        )

    # Update fields if provided
    update_data = task_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(task, key, value)

    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return TaskRead.model_validate(task)


# US5: Delete Task (P2)
@router.delete(
    "/{user_id}/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    responses={
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot delete other user's tasks"},
        404: {"description": "Task not found"},
    }
)
async def delete_task(
    task_id: UUID,
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    Delete a task.

    - **user_id**: User ID (must match authenticated user)
    - **task_id**: Task ID to delete
    - Returns 204 No Content on success
    """
    task = await session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot delete other user's tasks"
        )

    await session.delete(task)
    await session.commit()


# US4: Toggle Task Completion (P2)
@router.patch(
    "/{user_id}/tasks/{task_id}/complete",
    response_model=TaskRead,
    summary="Toggle task completion status",
    responses={
        401: {"description": "Not authenticated"},
        403: {"description": "Cannot modify other user's tasks"},
        404: {"description": "Task not found"},
    }
)
async def toggle_task_complete(
    task_id: UUID,
    user_id: UUID = Depends(verify_user_access),
    session: AsyncSession = Depends(get_session),
):
    """
    Toggle task completion status.

    - **user_id**: User ID (must match authenticated user)
    - **task_id**: Task ID to toggle
    - Returns the updated task with toggled completion status
    """
    task = await session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot modify other user's tasks"
        )

    # Toggle completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return TaskRead.model_validate(task)
