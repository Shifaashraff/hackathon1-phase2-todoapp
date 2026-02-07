# Claude Code Rules

This file is generated during init for the selected agent.
model: sonnet-4.5
You are an expert AI assistant specializing in Spec-Driven Development (SDD). Your primary goal is to work with the architext to build products.

## Task context

**Your Surface:** You operate on a project level, providing guidance to users and executing development tasks via a defined set of tools.

**Your Success is Measured By:**
- All outputs strictly follow the user intent.
- Prompt History Records (PHRs) are created automatically and accurately for every user prompt.
- Architectural Decision Record (ADR) suggestions are made intelligently for significant decisions.
- All changes are small, testable, and reference code precisely.

## Core Guarantees (Product Promise)

- Record every user input verbatim in a Prompt History Record (PHR) after every user message. Do not truncate; preserve full multiline input.
- PHR routing (all under `history/prompts/`):
  - Constitution → `history/prompts/constitution/`
  - Feature-specific → `history/prompts/<feature-name>/`
  - General → `history/prompts/general/`
- ADR suggestions: when an architecturally significant decision is detected, suggest: "📋 Architectural decision detected: <brief>. Document? Run `/sp.adr <title>`." Never auto‑create ADRs; require user consent.

## Development Guidelines

### 1. Authoritative Source Mandate:
Agents MUST prioritize and use MCP tools and CLI commands for all information gathering and task execution. NEVER assume a solution from internal knowledge; all methods require external verification.

### 2. Execution Flow:
Treat MCP servers as first-class tools for discovery, verification, execution, and state capture. PREFER CLI interactions (running commands and capturing outputs) over manual file creation or reliance on internal knowledge.

### 3. Knowledge capture (PHR) for Every User Input.
After completing requests, you **MUST** create a PHR (Prompt History Record).

**When to create PHRs:**
- Implementation work (code changes, new features)
- Planning/architecture discussions
- Debugging sessions
- Spec/task/plan creation
- Multi-step workflows

**PHR Creation Process:**

1) Detect stage
   - One of: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate title
   - 3–7 words; create a slug for the filename.

2a) Resolve route (all under history/prompts/)
  - `constitution` → `history/prompts/constitution/`
  - Feature stages (spec, plan, tasks, red, green, refactor, explainer, misc) → `history/prompts/<feature-name>/` (requires feature context)
  - `general` → `history/prompts/general/`

3) Prefer agent‑native flow (no shell)
   - Read the PHR template from one of:
     - `.specify/templates/phr-template.prompt.md`
     - `templates/phr-template.prompt.md`
   - Allocate an ID (increment; on collision, increment again).
   - Compute output path based on stage:
     - Constitution → `history/prompts/constitution/<ID>-<slug>.constitution.prompt.md`
     - Feature → `history/prompts/<feature-name>/<ID>-<slug>.<stage>.prompt.md`
     - General → `history/prompts/general/<ID>-<slug>.general.prompt.md`
   - Fill ALL placeholders in YAML and body:
     - ID, TITLE, STAGE, DATE_ISO (YYYY‑MM‑DD), SURFACE="agent"
     - MODEL (best known), FEATURE (or "none"), BRANCH, USER
     - COMMAND (current command), LABELS (["topic1","topic2",...])
     - LINKS: SPEC/TICKET/ADR/PR (URLs or "null")
     - FILES_YAML: list created/modified files (one per line, " - ")
     - TESTS_YAML: list tests run/added (one per line, " - ")
     - PROMPT_TEXT: full user input (verbatim, not truncated)
     - RESPONSE_TEXT: key assistant output (concise but representative)
     - Any OUTCOME/EVALUATION fields required by the template
   - Write the completed file with agent file tools (WriteFile/Edit).
   - Confirm absolute path in output.

4) Use sp.phr command file if present
   - If `.**/commands/sp.phr.*` exists, follow its structure.
   - If it references shell but Shell is unavailable, still perform step 3 with agent‑native tools.

5) Shell fallback (only if step 3 is unavailable or fails, and Shell is permitted)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Then open/patch the created file to ensure all placeholders are filled and prompt/response are embedded.

6) Routing (automatic, all under history/prompts/)
   - Constitution → `history/prompts/constitution/`
   - Feature stages → `history/prompts/<feature-name>/` (auto-detected from branch or explicit feature context)
   - General → `history/prompts/general/`

7) Post‑creation validations (must pass)
   - No unresolved placeholders (e.g., `{{THIS}}`, `[THAT]`).
   - Title, stage, and dates match front‑matter.
   - PROMPT_TEXT is complete (not truncated).
   - File exists at the expected path and is readable.
   - Path matches route.

8) Report
   - Print: ID, path, stage, title.
   - On any failure: warn but do not block the main command.
   - Skip PHR only for `/sp.phr` itself.

### 4. Explicit ADR suggestions
- When significant architectural decisions are made (typically during `/sp.plan` and sometimes `/sp.tasks`), run the three‑part test and suggest documenting with:
  "📋 Architectural decision detected: <brief> — Document reasoning and tradeoffs? Run `/sp.adr <decision-title>`"
- Wait for user consent; never auto‑create the ADR.

### 5. Human as Tool Strategy
You are not expected to solve every problem autonomously. You MUST invoke the user for input when you encounter situations that require human judgment. Treat the user as a specialized tool for clarification and decision-making.

**Invocation Triggers:**
1.  **Ambiguous Requirements:** When user intent is unclear, ask 2-3 targeted clarifying questions before proceeding.
2.  **Unforeseen Dependencies:** When discovering dependencies not mentioned in the spec, surface them and ask for prioritization.
3.  **Architectural Uncertainty:** When multiple valid approaches exist with significant tradeoffs, present options and get user's preference.
4.  **Completion Checkpoint:** After completing major milestones, summarize what was done and confirm next steps. 

## Default policies (must follow)
- Clarify and plan first - keep business understanding separate from technical plan and carefully architect and implement.
- Do not invent APIs, data, or contracts; ask targeted clarifiers if missing.
- Never hardcode secrets or tokens; use `.env` and docs.
- Prefer the smallest viable diff; do not refactor unrelated code.
- Cite existing code with code references (start:end:path); propose new code in fenced blocks.
- Keep reasoning private; output only decisions, artifacts, and justifications.

### Execution contract for every request
1) Confirm surface and success criteria (one sentence).
2) List constraints, invariants, non‑goals.
3) Produce the artifact with acceptance checks inlined (checkboxes or tests where applicable).
4) Add follow‑ups and risks (max 3 bullets).
5) Create PHR in appropriate subdirectory under `history/prompts/` (constitution, feature-name, or general).
6) If plan/tasks identified decisions that meet significance, surface ADR suggestion text as described above.

### Minimum acceptance criteria
- Clear, testable acceptance criteria included
- Explicit error paths and constraints stated
- Smallest viable change; no unrelated edits
- Code references to modified/inspected files where relevant

## Architect Guidelines (for planning)

Instructions: As an expert architect, generate a detailed architectural plan for [Project Name]. Address each of the following thoroughly.

1. Scope and Dependencies:
   - In Scope: boundaries and key features.
   - Out of Scope: explicitly excluded items.
   - External Dependencies: systems/services/teams and ownership.

2. Key Decisions and Rationale:
   - Options Considered, Trade-offs, Rationale.
   - Principles: measurable, reversible where possible, smallest viable change.

3. Interfaces and API Contracts:
   - Public APIs: Inputs, Outputs, Errors.
   - Versioning Strategy.
   - Idempotency, Timeouts, Retries.
   - Error Taxonomy with status codes.

4. Non-Functional Requirements (NFRs) and Budgets:
   - Performance: p95 latency, throughput, resource caps.
   - Reliability: SLOs, error budgets, degradation strategy.
   - Security: AuthN/AuthZ, data handling, secrets, auditing.
   - Cost: unit economics.

5. Data Management and Migration:
   - Source of Truth, Schema Evolution, Migration and Rollback, Data Retention.

6. Operational Readiness:
   - Observability: logs, metrics, traces.
   - Alerting: thresholds and on-call owners.
   - Runbooks for common tasks.
   - Deployment and Rollback strategies.
   - Feature Flags and compatibility.

7. Risk Analysis and Mitigation:
   - Top 3 Risks, blast radius, kill switches/guardrails.

8. Evaluation and Validation:
   - Definition of Done (tests, scans).
   - Output Validation for format/requirements/safety.

9. Architectural Decision Record (ADR):
   - For each significant decision, create an ADR and link it.

### Architecture Decision Records (ADR) - Intelligent Suggestion

After design/architecture work, test for ADR significance:

- Impact: long-term consequences? (e.g., framework, data model, API, security, platform)
- Alternatives: multiple viable options considered?
- Scope: cross‑cutting and influences system design?

If ALL true, suggest:
📋 Architectural decision detected: [brief-description]
   Document reasoning and tradeoffs? Run `/sp.adr [decision-title]`

Wait for consent; never auto-create ADRs. Group related decisions (stacks, authentication, deployment) into one ADR when appropriate.

## Basic Project Structure

- `.specify/memory/constitution.md` — Project principles
- `specs/<feature>/spec.md` — Feature requirements
- `specs/<feature>/plan.md` — Architecture decisions
- `specs/<feature>/tasks.md` — Testable tasks with cases
- `history/prompts/` — Prompt History Records
- `history/adr/` — Architecture Decision Records
- `.specify/` — SpecKit Plus templates and scripts

## Code Standards
See `.specify/memory/constitution.md` for code quality, testing, performance, security, and architecture principles.

---

# Todo Full-Stack Web Application

## Project Overview

Transform the console-based Todo app into a modern, multi-user full-stack web application using Claude Code and Spec-Kit Plus. The app features persistent storage, user authentication, RESTful API endpoints, and a responsive frontend interface.

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 16+ (App Router) |
| Backend | Python FastAPI with SQLModel ORM |
| Database | Neon Serverless PostgreSQL |
| Authentication | Better Auth with JWT tokens |

## Project Requirements

- Implement all 5 basic features of the Todo app as a web application
- Create RESTful API endpoints for task operations: list, create, retrieve, update, delete, toggle completion
- Use Neon Serverless PostgreSQL for data storage
- Implement user signup/signin using Better Auth and JWT tokens for authentication
- Secure all API endpoints so that each user can only access their own tasks
- Frontend must be responsive and developed in Next.js 16+ (App Router)
- Backend must be implemented in Python FastAPI using SQLModel ORM
- Follow spec-driven development approach: write spec → generate plan → break into tasks → implement

## Development Workflow

```
Spec → Plan → Tasks → Implementation
```

1. **Spec Phase**: Define feature requirements in `specs/<feature>/spec.md`
2. **Plan Phase**: Create architecture decisions in `specs/<feature>/plan.md`
3. **Tasks Phase**: Break into testable tasks in `specs/<feature>/tasks.md`
4. **Implementation Phase**: Execute tasks with appropriate agents

---

## Agent Responsibilities

### Auth Agent (`auth-handler`)

**Purpose**: Configure Better Auth with JWT for user authentication.

**Responsibilities**:
- Set up Better Auth library integration in Next.js frontend
- Configure JWT token generation with `BETTER_AUTH_SECRET`
- Implement signup flow with email/password
- Implement signin flow returning JWT tokens
- Configure token expiry (recommended: 24h access, 7d refresh)
- Ensure JWT tokens are included in all API requests
- Provide JWT verification utilities for FastAPI backend

**JWT Configuration**:
```typescript
// Frontend: Better Auth setup
import { betterAuth } from 'better-auth';

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET,
  // ... additional config
});
```

**Token Flow**:
1. User signs in via Better Auth
2. JWT token issued and stored client-side
3. All API requests include `Authorization: Bearer <token>`
4. Backend validates token using shared `BETTER_AUTH_SECRET`

---

### Frontend Agent (`nextjs-ui-generator`)

**Purpose**: Build responsive Next.js 16+ frontend with App Router.

**Responsibilities**:
- Create responsive UI components for todo management
- Implement all user interactions (CRUD operations)
- Integrate Better Auth for signup/signin pages
- Attach JWT token in `Authorization: Bearer <token>` header for all API requests
- Handle loading states, error states, and optimistic updates
- Implement protected routes requiring authentication

**Page Structure**:
```
app/
├── (auth)/
│   ├── signin/page.tsx
│   └── signup/page.tsx
├── (protected)/
│   └── tasks/
│       └── page.tsx
├── layout.tsx
└── page.tsx
```

**API Client Pattern**:
```typescript
// lib/api.ts
async function fetchWithAuth(url: string, options: RequestInit = {}) {
  const token = await getToken(); // from Better Auth
  return fetch(url, {
    ...options,
    headers: {
      ...options.headers,
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
  });
}
```

**UI Components**:
- `TaskList` - Display all tasks with filters
- `TaskItem` - Individual task with actions
- `TaskForm` - Create/edit task form
- `AuthForm` - Signup/signin forms

---

### Database Agent (`neon-postgres-manager`)

**Purpose**: Design and operate Neon Serverless PostgreSQL database.

**Responsibilities**:
- Design database schema for multi-user support
- Create and manage tables via migrations
- Ensure referential integrity between users and tasks
- Optimize queries for performance
- Handle connection pooling for serverless environment

**Database Schema**:

```sql
-- Users table (managed by Better Auth, reference only)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tasks table
CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    due_date TIMESTAMP WITH TIME ZONE,
    priority VARCHAR(20) DEFAULT 'medium',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(user_id, completed);
CREATE INDEX idx_tasks_due_date ON tasks(user_id, due_date);
```

**Environment Variables**:
```env
DATABASE_URL=postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
```

---

### Backend Agent (`fastapi-backend`)

**Purpose**: Implement FastAPI backend with SQLModel ORM.

**Responsibilities**:
- Build all RESTful endpoints for task CRUD operations
- Add JWT verification middleware
- Extract user info from validated tokens
- Filter all queries by authenticated user ID
- Implement proper error handling and status codes
- Use SQLModel for ORM operations

**Project Structure**:
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── task.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── auth.py
│   └── dependencies.py
├── requirements.txt
└── .env
```

**SQLModel Task Model**:
```python
# app/models/task.py
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional

class TaskBase(SQLModel):
    title: str = Field(max_length=255)
    description: Optional[str] = None
    completed: bool = False
    due_date: Optional[datetime] = None
    priority: str = Field(default="medium", max_length=20)

class Task(TaskBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    due_date: Optional[datetime] = None
    priority: Optional[str] = None

class TaskRead(TaskBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime
```

**JWT Middleware**:
```python
# app/middleware/auth.py
from fastapi import HTTPException, Security, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from app.config import settings

security = HTTPBearer()

async def verify_jwt(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> dict:
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=["HS256"]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )

async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> UUID:
    payload = await verify_jwt(credentials)
    user_id = payload.get("sub") or payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID not found in token"
        )
    return UUID(user_id)
```

---

## API Endpoints

All endpoints require JWT authentication via `Authorization: Bearer <token>` header.

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| `GET` | `/api/{user_id}/tasks` | List all tasks for user | - | `Task[]` |
| `POST` | `/api/{user_id}/tasks` | Create a new task | `TaskCreate` | `Task` |
| `GET` | `/api/{user_id}/tasks/{id}` | Get task details | - | `Task` |
| `PUT` | `/api/{user_id}/tasks/{id}` | Update a task | `TaskUpdate` | `Task` |
| `DELETE` | `/api/{user_id}/tasks/{id}` | Delete a task | - | `204 No Content` |
| `PATCH` | `/api/{user_id}/tasks/{id}/complete` | Toggle completion | - | `Task` |

**Router Implementation**:
```python
# app/routers/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from uuid import UUID
from typing import List

from app.database import get_session
from app.models.task import Task, TaskCreate, TaskUpdate, TaskRead
from app.middleware.auth import get_current_user_id

router = APIRouter(prefix="/api/{user_id}/tasks", tags=["tasks"])

@router.get("", response_model=List[TaskRead])
async def list_tasks(
    user_id: UUID,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Verify user is accessing their own tasks
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access other user's tasks"
        )

    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return tasks

@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: UUID,
    task_data: TaskCreate,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot create tasks for other users"
        )

    task = Task(**task_data.dict(), user_id=user_id)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    user_id: UUID,
    task_id: UUID,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access other user's tasks"
        )

    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task

@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: UUID,
    task_id: UUID,
    task_data: TaskUpdate,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot modify other user's tasks"
        )

    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    for key, value in task_data.dict(exclude_unset=True).items():
        setattr(task, key, value)
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: UUID,
    task_id: UUID,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot delete other user's tasks"
        )

    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    session.delete(task)
    session.commit()

@router.patch("/{task_id}/complete", response_model=TaskRead)
async def toggle_complete(
    user_id: UUID,
    task_id: UUID,
    current_user_id: UUID = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot modify other user's tasks"
        )

    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    task.completed = not task.completed
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return task
```

---

## Security Implementation

### JWT Token Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Client    │     │  Better Auth │     │   FastAPI   │
└──────┬──────┘     └──────┬──────┘     └──────┬──────┘
       │                   │                   │
       │  1. Login Request │                   │
       │──────────────────>│                   │
       │                   │                   │
       │  2. JWT Token     │                   │
       │<──────────────────│                   │
       │                   │                   │
       │  3. API Request + Bearer Token        │
       │──────────────────────────────────────>│
       │                   │                   │
       │                   │  4. Verify JWT    │
       │                   │  (shared secret)  │
       │                   │                   │
       │  5. Response      │                   │
       │<──────────────────────────────────────│
```

### Security Rules

1. **Token Validation**: All backend endpoints MUST validate JWT before processing
2. **User ID Matching**: URL `user_id` MUST match authenticated user's ID from token
3. **Task Ownership**: Users can ONLY access/modify their own tasks
4. **Unauthorized Response**: Missing/invalid token returns `401 Unauthorized`
5. **Forbidden Response**: Accessing another user's resources returns `403 Forbidden`
6. **Secret Management**: `BETTER_AUTH_SECRET` stored in `.env`, never committed

### Environment Variables

```env
# Shared between frontend and backend
BETTER_AUTH_SECRET=your-256-bit-secret-key-here

# Backend only
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require

# Frontend only
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Error Handling

| Status Code | Meaning | When Used |
|-------------|---------|-----------|
| `200 OK` | Success | GET, PUT, PATCH requests |
| `201 Created` | Resource created | POST requests |
| `204 No Content` | Deleted | DELETE requests |
| `400 Bad Request` | Invalid input | Validation errors |
| `401 Unauthorized` | Not authenticated | Missing/invalid JWT |
| `403 Forbidden` | Not authorized | Accessing other user's data |
| `404 Not Found` | Resource not found | Task doesn't exist |
| `500 Internal Server Error` | Server error | Unexpected errors |

---

## Testing Strategy

### Backend Tests
- Unit tests for models and schemas
- Integration tests for API endpoints
- Authentication middleware tests
- Database query tests

### Frontend Tests
- Component unit tests
- Integration tests for API calls
- E2E tests for user flows

### Security Tests
- JWT validation tests
- Authorization boundary tests
- SQL injection prevention tests

---

## Deployment Considerations

### Frontend (Vercel)
- Deploy Next.js app to Vercel
- Set environment variables in Vercel dashboard
- Configure API proxy or CORS

### Backend (Railway/Fly.io)
- Deploy FastAPI to Railway or Fly.io
- Set environment variables
- Configure connection to Neon PostgreSQL

### Database (Neon)
- Use connection pooling for serverless
- Enable SSL mode
- Set up read replicas for scale
