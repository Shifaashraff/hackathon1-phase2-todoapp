from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, List


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    title: str = Field(..., min_length=1, max_length=255)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries"
            }
        }


class TaskUpdate(BaseModel):
    """Schema for updating an existing task."""

    title: Optional[str] = Field(None, min_length=1, max_length=255)
    completed: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries and cook dinner",
                "completed": False
            }
        }


class TaskRead(BaseModel):
    """Schema for task response."""

    id: UUID
    title: str
    completed: bool
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "title": "Buy groceries",
                "completed": False,
                "user_id": "660e8400-e29b-41d4-a716-446655440001",
                "created_at": "2026-02-05T10:30:00Z",
                "updated_at": "2026-02-05T10:30:00Z"
            }
        }


class TaskListResponse(BaseModel):
    """Schema for task list response."""

    tasks: List[TaskRead]
    total: int

    class Config:
        json_schema_extra = {
            "example": {
                "tasks": [],
                "total": 0
            }
        }
