<!--
================================================================================
SYNC IMPACT REPORT
================================================================================
Version change: 0.0.0 → 1.0.0 (MAJOR - initial ratification)

Modified principles: N/A (initial creation)

Added sections:
- Core Principles (6 principles)
- Technology Standards
- Development Workflow
- Governance

Removed sections: N/A (initial creation)

Templates requiring updates:
- ✅ .specify/templates/plan-template.md (compatible - Constitution Check section exists)
- ✅ .specify/templates/spec-template.md (compatible - Requirements section aligns)
- ✅ .specify/templates/tasks-template.md (compatible - Phase structure supports workflow)

Follow-up TODOs: None
================================================================================
-->

# Multi-user Todo Web Application Constitution

## Core Principles

### I. User-Centric Design

Every interface and interaction MUST prioritize user experience and accessibility.

- Frontend MUST be responsive across desktop (≥1024px) and mobile (≥320px) viewports
- All user-facing operations MUST provide clear feedback (loading states, success/error messages)
- UI components MUST follow consistent design patterns throughout the application
- Forms MUST include client-side validation with meaningful error messages

**Rationale**: Users are the primary stakeholders; their experience determines product success.

### II. Security-First Authentication

All authentication and authorization mechanisms MUST follow security best practices.

- User authentication MUST use Better Auth with JWT tokens
- JWT tokens MUST be signed using the shared `BETTER_AUTH_SECRET` environment variable
- Access tokens MUST have configurable expiry (default: 24 hours)
- All API endpoints MUST verify JWT before processing requests
- Users MUST only access their own data (task ownership enforcement)
- Unauthorized requests MUST return `401 Unauthorized`
- Cross-user access attempts MUST return `403 Forbidden`
- Secrets MUST never be committed to version control; use `.env` files

**Rationale**: Security breaches destroy user trust; defense-in-depth is non-negotiable.

### III. Spec-Driven Development (NON-NEGOTIABLE)

All development MUST follow the Agentic Dev Stack workflow without manual coding outside Claude Code.

- Development flow: Spec → Plan → Tasks → Implementation
- Feature specifications MUST be written before implementation begins
- Implementation plans MUST document architecture decisions
- Tasks MUST be testable and independently verifiable
- All changes MUST be reproducible via spec-driven prompts
- Manual code edits outside Claude Code are prohibited

**Rationale**: Reproducibility and traceability ensure maintainable, auditable development.

### IV. Data Integrity and User Isolation

All data operations MUST ensure persistence, consistency, and proper user isolation.

- Database MUST be Neon Serverless PostgreSQL
- All task records MUST be associated with a valid `user_id`
- Foreign key constraints MUST enforce referential integrity
- Queries MUST filter by authenticated user ID to prevent data leakage
- Database migrations MUST be versioned and reversible
- Connection pooling MUST be configured for serverless environment

**Rationale**: Data integrity is the foundation of user trust and application reliability.

### V. RESTful API Standards

All backend endpoints MUST follow REST conventions and return consistent responses.

- Endpoints MUST follow pattern: `/api/{user_id}/tasks[/{id}][/action]`
- HTTP methods: GET (read), POST (create), PUT (update), DELETE (remove), PATCH (partial update)
- Response format MUST be JSON with consistent schema
- Status codes MUST follow HTTP standards (200, 201, 204, 400, 401, 403, 404, 500)
- All endpoints MUST include proper error messages in response body
- API MUST be implemented using Python FastAPI with SQLModel ORM

**Rationale**: Consistency in API design reduces integration errors and improves developer experience.

### VI. Technology Stack Compliance

All components MUST adhere to the defined technology stack without deviation.

| Layer | Technology | Version |
|-------|------------|---------|
| Frontend | Next.js (App Router) | 16+ |
| Backend | Python FastAPI | Latest stable |
| ORM | SQLModel | Latest stable |
| Database | Neon Serverless PostgreSQL | Latest |
| Authentication | Better Auth + JWT | Latest stable |

- No alternative frameworks or libraries without explicit constitution amendment
- All dependencies MUST be pinned to specific versions in lock files

**Rationale**: Stack consistency reduces complexity and enables team knowledge sharing.

## Technology Standards

### Frontend Requirements

- Framework: Next.js 16+ with App Router
- Routing: File-based routing under `app/` directory
- State management: React hooks and server components where appropriate
- API client: Fetch with `Authorization: Bearer <token>` header
- Styling: Consistent design system (Tailwind CSS recommended)

### Backend Requirements

- Framework: Python FastAPI
- ORM: SQLModel (SQLAlchemy + Pydantic)
- Authentication: JWT verification middleware
- Validation: Pydantic models for request/response schemas
- Error handling: Structured exception handlers with proper status codes

### Database Requirements

- Provider: Neon Serverless PostgreSQL
- Schema: Users table (Better Auth managed), Tasks table (application managed)
- Indexes: On `user_id`, `completed`, `due_date` for query performance
- SSL: Required for all connections (`sslmode=require`)

## Development Workflow

### Agentic Dev Stack Process

```
1. /sp.specify  → Create feature specification
2. /sp.plan     → Generate implementation plan
3. /sp.tasks    → Break into actionable tasks
4. /sp.implement → Execute tasks via agents
```

### Agent Responsibilities

| Agent | Responsibility | Invocation |
|-------|---------------|------------|
| Auth Agent | Better Auth setup, JWT configuration | `auth-handler` |
| Frontend Agent | Next.js UI, components, API integration | `nextjs-ui-generator` |
| Database Agent | Schema design, migrations, queries | `neon-postgres-manager` |
| Backend Agent | FastAPI endpoints, middleware, models | `fastapi-backend` |

### Quality Gates

- [ ] Spec approved before planning begins
- [ ] Plan approved before task generation
- [ ] Tasks reviewed before implementation
- [ ] All tests pass before feature completion
- [ ] Security review for authentication changes
- [ ] PHR created for every significant interaction

## Governance

### Amendment Process

1. Propose amendment with rationale
2. Document impact on existing artifacts
3. Obtain explicit approval
4. Update constitution with version increment
5. Propagate changes to dependent templates
6. Create ADR if architecturally significant

### Version Policy

- **MAJOR** (X.0.0): Incompatible principle changes, removed requirements
- **MINOR** (0.X.0): New principles added, expanded guidance
- **PATCH** (0.0.X): Clarifications, typo fixes, non-semantic changes

### Compliance

- All PRs MUST verify constitution compliance
- Deviations MUST be documented and justified
- Constitution supersedes conflicting documentation
- See `CLAUDE.md` for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2026-02-05 | **Last Amended**: 2026-02-05
