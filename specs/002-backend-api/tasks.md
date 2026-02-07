# Tasks: Backend & API

**Input**: Design documents from `/specs/002-backend-api/`
**Prerequisites**: plan.md (✅), spec.md (✅), research.md (✅), data-model.md (✅), contracts/tasks-api.yaml (✅)

**Tests**: Not explicitly requested in spec - tests are OPTIONAL. Implementation tasks only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

**Status**: ✅ **ALL TASKS COMPLETE** (55/55)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5, US6)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/` at repository root
- FastAPI structure under `backend/app/`
- Models under `backend/app/models/`
- Routers under `backend/app/routers/`

---

## Phase 1: Setup (Shared Infrastructure) ✅

**Purpose**: Project initialization and basic structure

- [x] T001 Create backend project directory structure per implementation plan
- [x] T002 Create requirements.txt with FastAPI, SQLModel, PyJWT, uvicorn, asyncpg, python-dotenv in backend/requirements.txt
- [x] T003 [P] Create environment configuration files backend/.env.example and backend/.env
- [x] T004 [P] Create .gitignore for Python/FastAPI project in backend/.gitignore
- [x] T005 Create configuration module with Settings class in backend/app/config.py
- [x] T006 Create __init__.py files in backend/app/, backend/app/models/, backend/app/schemas/, backend/app/routers/, backend/app/middleware/

**Checkpoint**: ✅ Project structure created with all dependencies specified

---

## Phase 2: Foundational (Blocking Prerequisites) ✅

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T007 Create database connection module with async engine in backend/app/database.py
- [x] T008 Create Task SQLModel entity in backend/app/models/task.py
- [x] T009 [P] Create Pydantic schemas (TaskCreate, TaskUpdate, TaskRead, TaskListResponse) in backend/app/schemas/task.py
- [x] T010 [P] Create ErrorResponse schema in backend/app/schemas/error.py
- [x] T011 Create JWT verification dependency using PyJWT in backend/app/middleware/auth.py
- [x] T012 Create user access verification dependency in backend/app/dependencies.py
- [x] T013 Create FastAPI main application with CORS in backend/app/main.py
- [x] T014 Create database table initialization on startup in backend/app/main.py

**Checkpoint**: ✅ Foundation ready - Database connected, Task model defined, JWT middleware working

---

## Phase 3: User Story 1 - List User Tasks (Priority: P1) 🎯 MVP ✅

**Goal**: Authenticated users can retrieve all their tasks via GET /api/{user_id}/tasks

**Independent Test**: Send authenticated GET request, verify response contains only requesting user's tasks

### Implementation for User Story 1

- [x] T015 [US1] Create tasks router file with prefix /api/{user_id}/tasks in backend/app/routers/tasks.py
- [x] T016 [US1] Implement GET /api/{user_id}/tasks endpoint returning TaskListResponse in backend/app/routers/tasks.py
- [x] T017 [US1] Add JWT authentication dependency to list endpoint
- [x] T018 [US1] Add user_id verification (URL must match token user_id)
- [x] T019 [US1] Add query filtering by user_id to return only user's tasks
- [x] T020 [US1] Include router in main.py application

**Checkpoint**: ✅ GET /api/{user_id}/tasks returns user's tasks with proper auth and 401/403 for unauthorized

---

## Phase 4: User Story 2 - Create New Task (Priority: P1) 🎯 MVP ✅

**Goal**: Authenticated users can create tasks via POST /api/{user_id}/tasks

**Independent Test**: Send authenticated POST with valid title, verify task created and returned with 201

### Implementation for User Story 2

- [x] T021 [US2] Implement POST /api/{user_id}/tasks endpoint in backend/app/routers/tasks.py
- [x] T022 [US2] Add request body validation using TaskCreate schema
- [x] T023 [US2] Add JWT authentication and user_id verification dependencies
- [x] T024 [US2] Create task with user_id from authenticated user
- [x] T025 [US2] Return created task with 201 status code
- [x] T026 [US2] Add validation error handling for empty/invalid title (400)

**Checkpoint**: ✅ POST /api/{user_id}/tasks creates task with proper validation and returns 201

---

## Phase 5: User Story 3 - Update Existing Task (Priority: P2) ✅

**Goal**: Authenticated users can update their tasks via PUT /api/{user_id}/tasks/{id}

**Independent Test**: Send authenticated PUT with updated data, verify changes persisted

### Implementation for User Story 3

- [x] T027 [US3] Implement PUT /api/{user_id}/tasks/{task_id} endpoint in backend/app/routers/tasks.py
- [x] T028 [US3] Add request body validation using TaskUpdate schema
- [x] T029 [US3] Add task existence check returning 404 if not found
- [x] T030 [US3] Add task ownership verification (task.user_id must match authenticated user)
- [x] T031 [US3] Update task fields and set updated_at timestamp
- [x] T032 [US3] Return updated task with 200 status code

**Checkpoint**: ✅ PUT /api/{user_id}/tasks/{id} updates task with proper ownership checks

---

## Phase 6: User Story 4 - Toggle Task Completion (Priority: P2) ✅

**Goal**: Authenticated users can toggle completion via PATCH /api/{user_id}/tasks/{id}/complete

**Independent Test**: Send PATCH request, verify completed status toggles each time

### Implementation for User Story 4

- [x] T033 [US4] Implement PATCH /api/{user_id}/tasks/{task_id}/complete endpoint in backend/app/routers/tasks.py
- [x] T034 [US4] Add task existence check returning 404 if not found
- [x] T035 [US4] Add task ownership verification
- [x] T036 [US4] Toggle completed boolean field (true→false, false→true)
- [x] T037 [US4] Update updated_at timestamp on toggle
- [x] T038 [US4] Return updated task with 200 status code

**Checkpoint**: ✅ PATCH /api/{user_id}/tasks/{id}/complete toggles completion status

---

## Phase 7: User Story 5 - Delete Task (Priority: P2) ✅

**Goal**: Authenticated users can delete their tasks via DELETE /api/{user_id}/tasks/{id}

**Independent Test**: Send authenticated DELETE, verify task is removed from database

### Implementation for User Story 5

- [x] T039 [US5] Implement DELETE /api/{user_id}/tasks/{task_id} endpoint in backend/app/routers/tasks.py
- [x] T040 [US5] Add task existence check returning 404 if not found
- [x] T041 [US5] Add task ownership verification returning 403 if not owner
- [x] T042 [US5] Delete task from database
- [x] T043 [US5] Return 204 No Content status code

**Checkpoint**: ✅ DELETE /api/{user_id}/tasks/{id} removes task with proper ownership checks

---

## Phase 8: User Story 6 - Get Single Task (Priority: P3) ✅

**Goal**: Authenticated users can get a single task via GET /api/{user_id}/tasks/{id}

**Independent Test**: Send authenticated GET with task ID, verify correct task returned

### Implementation for User Story 6

- [x] T044 [US6] Implement GET /api/{user_id}/tasks/{task_id} endpoint in backend/app/routers/tasks.py
- [x] T045 [US6] Add task existence check returning 404 if not found
- [x] T046 [US6] Add task ownership verification returning 403 if not owner
- [x] T047 [US6] Return task with 200 status code

**Checkpoint**: ✅ GET /api/{user_id}/tasks/{id} returns single task with proper ownership checks

---

## Phase 9: Polish & Cross-Cutting Concerns ✅

**Purpose**: Error handling, documentation, and final polish

- [x] T048 Add global exception handler for HTTPException in backend/app/main.py
- [x] T049 Add database error handling (503 Service Unavailable) in backend/app/main.py
- [x] T050 Add request validation error handler (400 Bad Request) in backend/app/main.py
- [x] T051 Verify OpenAPI/Swagger documentation auto-generation at /docs
- [x] T052 Add health check endpoint GET /health in backend/app/main.py
- [x] T053 Add CORS configuration for frontend origin (http://localhost:3000)
- [x] T054 Create schemas/__init__.py with all schema exports in backend/app/schemas/__init__.py
- [x] T055 Create models/__init__.py with Task export in backend/app/models/__init__.py

**Checkpoint**: ✅ All error scenarios handled, API docs accessible, CORS configured

---

## Dependencies

```text
Phase 1 (Setup) ✅
    │
    ▼
Phase 2 (Foundational) ✅ ─── BLOCKING ───┐
    │                                      │
    ▼                                      ▼
Phase 3 (US1: List) ✅ ──────────► Phase 4 (US2: Create) ✅
    │                                      │
    └───────────────┬──────────────────────┘
                    ▼
    ┌───────────────┼───────────────┐
    ▼               ▼               ▼
Phase 5 ✅      Phase 6 ✅      Phase 7 ✅
(US3: Update)   (US4: Toggle)   (US5: Delete)
    │               │               │
    └───────────────┼───────────────┘
                    ▼
            Phase 8 (US6: Get Single) ✅
                    │
                    ▼
            Phase 9 (Polish) ✅
```

---

## Implementation Summary

| Phase | User Story | Tasks | Status |
|-------|------------|-------|--------|
| 1 | Setup | 6 | ✅ Complete |
| 2 | Foundational | 8 | ✅ Complete |
| 3 | US1: List Tasks (P1) | 6 | ✅ Complete |
| 4 | US2: Create Task (P1) | 6 | ✅ Complete |
| 5 | US3: Update Task (P2) | 6 | ✅ Complete |
| 6 | US4: Toggle Complete (P2) | 6 | ✅ Complete |
| 7 | US5: Delete Task (P2) | 5 | ✅ Complete |
| 8 | US6: Get Single (P3) | 4 | ✅ Complete |
| 9 | Polish | 8 | ✅ Complete |
| **Total** | | **55** | ✅ **ALL COMPLETE** |

## Files Created

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── task.py
│   │   └── error.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py
│   └── middleware/
│       ├── __init__.py
│       └── auth.py
├── .env
├── .env.example
├── .gitignore
└── requirements.txt
```
