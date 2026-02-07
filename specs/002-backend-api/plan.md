# Implementation Plan: Backend & API

**Branch**: `002-backend-api` | **Date**: 2026-02-05 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-backend-api/spec.md`

## Summary

Implement a Python FastAPI backend with RESTful API endpoints for task management. The backend will verify JWT tokens from the frontend, enforce user task ownership, and provide full CRUD operations with proper error handling and automatic OpenAPI documentation.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: FastAPI, SQLModel, PyJWT, uvicorn, python-dotenv
**Storage**: Neon Serverless PostgreSQL (via DATABASE_URL)
**Testing**: pytest, httpx (for async testing)
**Target Platform**: Linux server / Docker container
**Project Type**: Web application (backend component)
**Performance Goals**: <500ms response time, 100 concurrent requests
**Constraints**: JWT verification required, user isolation enforced
**Scale/Scope**: 6 API endpoints, 1 main entity (Task)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. User-Centric Design | N/A (backend API) | ✅ N/A |
| II. Security-First Auth | JWT verification, BETTER_AUTH_SECRET | ✅ PASS |
| III. Spec-Driven Dev | Following Spec → Plan → Tasks workflow | ✅ PASS |
| IV. Data Integrity | Neon PostgreSQL, user_id filtering, FK constraints | ✅ PASS |
| V. RESTful API Standards | /api/{user_id}/tasks pattern, proper status codes | ✅ PASS |
| VI. Tech Stack Compliance | FastAPI, SQLModel, Neon PostgreSQL | ✅ PASS |

**Gate Result**: ✅ ALL PASSED - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/002-backend-api/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── tasks-api.yaml   # OpenAPI specification
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks)
```

### Source Code (repository root)

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Environment configuration
│   ├── database.py          # Database connection and session
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task SQLModel
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── task.py          # Pydantic request/response schemas
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py         # Task CRUD endpoints
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── auth.py          # JWT verification middleware
│   └── dependencies.py      # Shared dependencies
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Test fixtures
│   └── test_tasks.py        # Task endpoint tests
├── requirements.txt
├── .env.example
├── .env
└── .gitignore
```

**Structure Decision**: Standard FastAPI project structure with separation of models, schemas, routers, and middleware.

## Complexity Tracking

> No violations detected. Structure follows standard FastAPI conventions.

---

## Phase 0: Research Summary

See [research.md](./research.md) for detailed findings.

### Key Decisions

| Topic | Decision | Rationale |
|-------|----------|-----------|
| Framework | FastAPI | Constitution requirement, async support, auto-docs |
| ORM | SQLModel | Constitution requirement, Pydantic + SQLAlchemy |
| JWT Library | PyJWT | Lightweight, widely used, HS256 support |
| Database Driver | asyncpg | Async PostgreSQL driver for FastAPI |
| Validation | Pydantic v2 | Built into FastAPI, type-safe |

---

## Phase 1: Design Summary

### Data Model

See [data-model.md](./data-model.md) for entity definitions.

**Backend Entities**:
- `Task`: id, title, completed, user_id, created_at, updated_at

### API Contracts

See [contracts/tasks-api.yaml](./contracts/tasks-api.yaml) for OpenAPI specification.

**Task Endpoints**:
- `GET /api/{user_id}/tasks` - List all tasks
- `POST /api/{user_id}/tasks` - Create task
- `GET /api/{user_id}/tasks/{task_id}` - Get single task
- `PUT /api/{user_id}/tasks/{task_id}` - Update task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle completion

### Quickstart

See [quickstart.md](./quickstart.md) for setup instructions.

---

## Milestones

### M1: Project Setup
- Initialize FastAPI project structure
- Configure SQLModel ORM with Neon PostgreSQL
- Set up environment variables (DATABASE_URL, BETTER_AUTH_SECRET)
- Create database connection and session management

### M2: Middleware Implementation
- Create JWT verification middleware using PyJWT
- Extract user_id from validated token
- Return 401 for invalid/missing/expired tokens
- Create dependency for authenticated routes

### M3: API Endpoints
- Implement GET /api/{user_id}/tasks (list)
- Implement POST /api/{user_id}/tasks (create)
- Implement GET /api/{user_id}/tasks/{id} (retrieve)
- Implement PUT /api/{user_id}/tasks/{id} (update)
- Implement DELETE /api/{user_id}/tasks/{id} (delete)
- Implement PATCH /api/{user_id}/tasks/{id}/complete (toggle)
- Enforce user_id matching and ownership

### M4: Error Handling & Validation
- Implement proper HTTP status codes (200, 201, 204, 400, 401, 403, 404)
- Add request payload validation via Pydantic schemas
- Create consistent error response format
- Handle database errors gracefully

### M5: Testing & Documentation
- Verify OpenAPI/Swagger auto-generation
- Test all endpoints with JWT authentication
- Validate ownership enforcement
- Test error scenarios

---

## Post-Design Constitution Re-Check

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. User-Centric Design | N/A (backend API) | ✅ N/A |
| II. Security-First Auth | JWT middleware, token validation, user matching | ✅ PASS |
| III. Spec-Driven Dev | Plan complete, ready for /sp.tasks | ✅ PASS |
| IV. Data Integrity | SQLModel with FK, user_id filtering | ✅ PASS |
| V. RESTful API Standards | All 6 endpoints follow pattern, proper codes | ✅ PASS |
| VI. Tech Stack Compliance | FastAPI, SQLModel, Neon PostgreSQL | ✅ PASS |

**Final Gate Result**: ✅ ALL PASSED - Ready for task generation

---

## Next Steps

1. Run `/sp.tasks` to generate actionable implementation tasks
2. Execute tasks via `fastapi-backend` and `neon-postgres-manager` agents
3. Create PHR for each significant implementation step
