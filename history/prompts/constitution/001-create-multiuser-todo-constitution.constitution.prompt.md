---
id: 001
title: Create Multi-user Todo Web App Constitution
stage: constitution
date: 2026-02-05
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: spec1
user: system
command: /sp.constitution
labels: ["constitution", "setup", "multi-user", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - null
---

## Prompt

Project: Multi-user Web Application with Persistent Storage

Core principles:
- User-centric design with responsive frontend
- Security-first approach with JWT-based authentication
- Spec-driven development workflow using Claude Code (no manual coding)
- Reproducibility of all flows: frontend, backend, and database integration
- Data integrity and user isolation across all operations

Key standards:
- Frontend built with Next.js 16+ (App Router)
- Backend developed using Python FastAPI with SQLModel ORM
- RESTful API endpoints implemented for task management
- Authentication handled via Better Auth with JWT tokens
- Database: Neon Serverless PostgreSQL with persistent storage
- API requests must enforce user ownership and JWT verification
- All components must adhere to project's Agentic Dev Stack workflow

Constraints:
- Authentication: signup/signin flows must be fully functional
- JWT tokens configured using shared secret environment variable (BETTER_AUTH_SECRET)
- All API endpoints must filter queries by authenticated user ID
- Frontend must be responsive (desktop + mobile)
- No direct manual coding outside of Claude Code tasks
- Database must ensure data persistence and user task isolation

Success criteria:
- Users can signup/signin, maintain session, and see correct UI states
- JWT tokens issued correctly and validated on backend
- RESTful endpoints perform CRUD operations correctly for authenticated users
- Data stored persistently in Neon PostgreSQL and linked to correct user
- Full end-to-end flow (frontend → JWT → backend → database) works without manual intervention
- All development steps reproducible via spec-driven prompts and Claude Code

## Response snapshot

Created constitution v1.0.0 for Multi-user Todo Web Application with 6 core principles:
1. User-Centric Design - responsive frontend requirements
2. Security-First Authentication - JWT/Better Auth requirements
3. Spec-Driven Development (NON-NEGOTIABLE) - workflow enforcement
4. Data Integrity and User Isolation - Neon PostgreSQL requirements
5. RESTful API Standards - endpoint patterns and status codes
6. Technology Stack Compliance - pinned stack (Next.js 16+, FastAPI, SQLModel, Neon)

Added sections: Technology Standards, Development Workflow, Governance
All templates verified compatible. No follow-up TODOs.

## Outcome

- ✅ Impact: Established foundational governance for multi-user todo web application
- 🧪 Tests: N/A (constitution document)
- 📁 Files: .specify/memory/constitution.md (created)
- 🔁 Next prompts: /sp.specify to create feature specification
- 🧠 Reflection: Constitution covers all user requirements; principles are testable and enforceable

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): Standard constitution creation
- Next experiment (smallest change to try): Verify constitution compliance during /sp.plan
