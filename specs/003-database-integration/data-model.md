# Data Model: Database & Integration

**Feature**: 003-database-integration
**Date**: 2026-02-05

## Overview

This document describes the complete database schema for the multi-user todo application, showing the relationship between users and tasks with proper foreign key constraints for data integrity.

## Database Schema

### Users Table

Managed by Better Auth system. Backend references this table via foreign key.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique user identifier |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User's email address |
| password_hash | VARCHAR(255) | NOT NULL | Hashed password |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Account creation time |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Last update time |

### Tasks Table

Stores user tasks with ownership tracking.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, DEFAULT gen_random_uuid() | Unique task identifier |
| title | VARCHAR(255) | NOT NULL | Task title/description |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Completion status |
| user_id | UUID | NOT NULL, FK → users(id) | Task owner reference |
| created_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Task creation time |
| updated_at | TIMESTAMP WITH TIME ZONE | NOT NULL, DEFAULT NOW() | Last update time |

### Indexes

| Index Name | Table | Columns | Purpose |
|------------|-------|---------|---------|
| tasks_pkey | tasks | id | Primary key lookup |
| idx_tasks_user_id | tasks | user_id | Filter tasks by user |
| idx_tasks_user_completed | tasks | (user_id, completed) | Filter by user and completion status |

## Relationships

```
┌──────────────┐         ┌──────────────┐
│    users     │         │    tasks     │
├──────────────┤         ├──────────────┤
│ id (PK)      │◄────────│ id (PK)      │
│ email        │   1:N   │ title        │
│ password_hash│         │ completed    │
│ created_at   │         │ user_id (FK) │
│ updated_at   │         │ created_at   │
└──────────────┘         │ updated_at   │
                         └──────────────┘
```

**Relationship Rules**:
- One User can have many Tasks (1:N)
- Each Task belongs to exactly one User
- Deleting a User cascades to delete all their Tasks
- Task queries MUST filter by user_id for isolation

## Database DDL

Complete SQL schema in [contracts/schema.sql](./contracts/schema.sql).

## SQLModel Mappings

### Task Entity (Already Implemented)

```python
# backend/app/models/task.py
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    title: str = Field(max_length=255, nullable=False)
    completed: bool = Field(default=False, nullable=False)
    user_id: UUID = Field(nullable=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
```

## Data Flow

### Create Task Flow

```
1. Frontend: User submits task form
2. Frontend: API client attaches JWT token
3. Backend: JWT middleware extracts user_id from token
4. Backend: verify_user_access ensures URL user_id matches token
5. Backend: Task router creates Task with user_id
6. SQLModel: Converts Task to SQL INSERT
7. asyncpg: Executes parameterized INSERT query
8. Neon: Persists task row to database
9. Neon: Returns inserted row
10. Backend: Returns TaskRead response
11. Frontend: Displays new task in list
```

### List Tasks Flow

```
1. Frontend: User navigates to tasks page
2. Frontend: API client attaches JWT token
3. Backend: JWT middleware extracts user_id from token
4. Backend: verify_user_access ensures URL user_id matches token
5. Backend: Task router queries: SELECT * FROM tasks WHERE user_id = ?
6. asyncpg: Executes parameterized SELECT with user_id filter
7. Neon: Returns only user's tasks
8. Backend: Returns TaskListResponse
9. Frontend: Displays user's tasks
```

## Data Integrity Guarantees

### User Isolation

- All SELECT queries include `WHERE user_id = ?`
- UPDATE/DELETE queries verify task.user_id matches authenticated user
- Foreign key prevents orphaned tasks
- No user can access another user's tasks

### Referential Integrity

- Foreign key constraint: `tasks.user_id → users.id`
- ON DELETE CASCADE: Removing user removes all their tasks
- NOT NULL constraints prevent invalid data
- UUID type ensures unique identifiers

### Transaction Safety

- SQLModel uses database transactions automatically
- Failed operations rollback changes
- Concurrent operations isolated by database

## Connection Configuration

### Environment Variables (Already Set)

```env
DATABASE_URL=postgresql://neondb_owner:npg_V0oMyhNxu4LD@ep-tiny-poetry-ai9ib0yd-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require
```

### Connection Pool Settings

Neon pooler provides:
- Automatic connection pooling
- Connection limit: ~100 connections
- Idle timeout: 60 seconds
- SSL/TLS encryption enforced
