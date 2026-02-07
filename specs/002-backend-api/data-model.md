# Data Model: Backend & API

**Feature**: 002-backend-api
**Date**: 2026-02-05

## Overview

This document defines the data entities for the backend API. The primary entity is Task, which represents a user's task item stored in Neon PostgreSQL.

## Entities

### Task

Represents a user's task item in the system.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| id | UUID | Unique task identifier | Primary key, auto-generated |
| title | VARCHAR(255) | Task title/description | Required, max 255 chars |
| completed | BOOLEAN | Completion status | Required, default false |
| user_id | UUID | Owner user reference | Required, FK to users.id |
| created_at | TIMESTAMP WITH TIME ZONE | Creation timestamp | Required, auto-set |
| updated_at | TIMESTAMP WITH TIME ZONE | Last modification | Required, auto-updated |

**SQLModel Definition**:

```python
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    title: str = Field(max_length=255, nullable=False)
    completed: bool = Field(default=False, nullable=False)
    user_id: UUID = Field(nullable=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
```

### User (Reference Only)

User entity is managed by Better Auth system. Backend only references user_id.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| id | UUID | Unique user identifier | Primary key |
| email | VARCHAR(255) | User's email address | Unique, required |

**Note**: Users table is created/managed by Better Auth. The tasks table references it via foreign key.

## Database Schema

### SQL Migration

```sql
-- Create tasks table
CREATE TABLE IF NOT EXISTS tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    user_id UUID NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_tasks_user_id
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

-- Create indexes for query performance
CREATE INDEX IF NOT EXISTS idx_tasks_user_id ON tasks(user_id);
CREATE INDEX IF NOT EXISTS idx_tasks_user_completed ON tasks(user_id, completed);
```

## Request/Response Schemas

### TaskCreate (Request)

For POST /api/{user_id}/tasks

```python
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries"
            }
        }
```

### TaskUpdate (Request)

For PUT /api/{user_id}/tasks/{id}

```python
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    completed: Optional[bool] = None

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries and cook dinner",
                "completed": False
            }
        }
```

### TaskRead (Response)

For all task responses

```python
class TaskRead(BaseModel):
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
```

### TaskListResponse (Response)

For GET /api/{user_id}/tasks

```python
class TaskListResponse(BaseModel):
    tasks: List[TaskRead]
    total: int

    class Config:
        json_schema_extra = {
            "example": {
                "tasks": [...],
                "total": 5
            }
        }
```

### ErrorResponse (Response)

For all error responses

```python
class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int

    class Config:
        json_schema_extra = {
            "example": {
                "error": "NOT_FOUND",
                "message": "Task not found",
                "status_code": 404
            }
        }
```

## Validation Rules

### Task Title
- Required (non-empty)
- Minimum length: 1 character
- Maximum length: 255 characters
- Whitespace-only strings rejected

### Task Completed
- Boolean value only
- Defaults to false on creation
- Toggled via PATCH endpoint

### User ID
- Must be valid UUID
- Must match authenticated user from JWT
- Cross-user access returns 403

## State Transitions

### Task Lifecycle

```
Created (completed=false)
        │
        ▼
   ┌────────────┐
   │ Incomplete │◄────────┐
   └─────┬──────┘         │
         │ PATCH /complete│
         ▼                │
   ┌────────────┐         │
   │  Complete  │─────────┘
   └─────┬──────┘ PATCH /complete
         │
         ▼
      Deleted
   (DELETE endpoint)
```

## Relationships

```
┌─────────┐         ┌─────────┐
│  User   │◄────────│  Task   │
└─────────┘   N:1   └─────────┘
```

- One User has many Tasks (1:N)
- Tasks belong to exactly one User
- Deleting a User cascades to delete all their Tasks
