# Implementation Plan: Frontend & Authentication

**Branch**: `001-frontend-auth` | **Date**: 2026-02-05 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-frontend-auth/spec.md`

## Summary

Implement a responsive Next.js 16+ frontend with Better Auth JWT integration for user signup, signin, dashboard, and task list views. The frontend will handle authentication state, protected routing, and automatic JWT token attachment to all API requests.

## Technical Context

**Language/Version**: TypeScript 5.x, Node.js 20+
**Primary Dependencies**: Next.js 16+, Better Auth, React 19+, Tailwind CSS
**Storage**: N/A (frontend only - backend handles persistence)
**Testing**: Jest + React Testing Library, Playwright for E2E
**Target Platform**: Web browsers (Chrome, Firefox, Safari, Edge - last 2 versions)
**Project Type**: Web application (frontend component)
**Performance Goals**: Page loads <3s, form validation <100ms
**Constraints**: Responsive 320px-1920px, JWT token auto-attachment
**Scale/Scope**: Multi-user application, 4 main pages (signup, signin, dashboard, tasks)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. User-Centric Design | Responsive 320px-1920px, loading states, validation feedback | ✅ PASS |
| II. Security-First Auth | Better Auth + JWT, BETTER_AUTH_SECRET env var | ✅ PASS |
| III. Spec-Driven Dev | Following Spec → Plan → Tasks workflow | ✅ PASS |
| IV. Data Integrity | N/A (frontend only) | ✅ N/A |
| V. RESTful API Standards | API client will use proper endpoints | ✅ PASS |
| VI. Tech Stack Compliance | Next.js 16+ App Router, Better Auth | ✅ PASS |

**Gate Result**: ✅ ALL PASSED - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/001-frontend-auth/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── auth-api.yaml    # Authentication API contract
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks)
```

### Source Code (repository root)

```text
frontend/
├── app/
│   ├── (auth)/
│   │   ├── signin/
│   │   │   └── page.tsx
│   │   └── signup/
│   │       └── page.tsx
│   ├── (protected)/
│   │   ├── dashboard/
│   │   │   └── page.tsx
│   │   └── tasks/
│   │       └── page.tsx
│   ├── layout.tsx
│   ├── page.tsx
│   └── globals.css
├── components/
│   ├── ui/
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Card.tsx
│   │   └── LoadingSpinner.tsx
│   ├── auth/
│   │   ├── SignupForm.tsx
│   │   ├── SigninForm.tsx
│   │   └── AuthGuard.tsx
│   ├── layout/
│   │   ├── Header.tsx
│   │   ├── Navigation.tsx
│   │   └── MobileMenu.tsx
│   └── tasks/
│       ├── TaskList.tsx
│       ├── TaskItem.tsx
│       └── EmptyState.tsx
├── lib/
│   ├── auth.ts          # Better Auth client configuration
│   ├── api.ts           # API client with JWT attachment
│   └── utils.ts         # Utility functions
├── hooks/
│   ├── useAuth.ts       # Authentication state hook
│   └── useTasks.ts      # Tasks data fetching hook
├── types/
│   └── index.ts         # TypeScript type definitions
├── .env.local           # Environment variables (gitignored)
├── .env.example         # Environment template
├── next.config.js
├── tailwind.config.js
├── tsconfig.json
└── package.json
```

**Structure Decision**: Web application structure selected. Frontend-only for this feature; backend is separate feature (Spec 2).

## Complexity Tracking

> No violations detected. Structure follows standard Next.js App Router conventions.

---

## Phase 0: Research Summary

See [research.md](./research.md) for detailed findings.

### Key Decisions

| Topic | Decision | Rationale |
|-------|----------|-----------|
| Auth Library | Better Auth v1.x | Constitution requirement, built-in JWT support |
| Styling | Tailwind CSS | Rapid development, responsive utilities |
| State Management | React hooks + Context | Sufficient for auth state, no Redux needed |
| API Client | Custom fetch wrapper | Simple, no external dependencies |
| Form Handling | React Hook Form + Zod | Type-safe validation, good DX |

---

## Phase 1: Design Summary

### Data Model

See [data-model.md](./data-model.md) for entity definitions.

**Frontend Entities**:
- `User` (from auth): id, email, createdAt
- `Session`: token, expiresAt, user
- `Task`: id, title, completed, userId, createdAt, updatedAt

### API Contracts

See [contracts/auth-api.yaml](./contracts/auth-api.yaml) for OpenAPI specification.

**Authentication Endpoints** (consumed by frontend):
- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/signin` - Authenticate and receive JWT
- `POST /api/auth/signout` - End session
- `GET /api/auth/session` - Get current session

**Task Endpoints** (consumed by frontend):
- `GET /api/{user_id}/tasks` - List user's tasks
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion

### Quickstart

See [quickstart.md](./quickstart.md) for setup instructions.

---

## Milestones

### M1: Project Setup
- Initialize Next.js 16+ project with TypeScript
- Configure Tailwind CSS
- Set up project folder structure
- Create environment configuration

### M2: Authentication Setup
- Integrate Better Auth client
- Configure JWT handling
- Set up BETTER_AUTH_SECRET environment variable
- Create auth context and hooks

### M3: UI Development
- Build signup page with form validation
- Build signin page with form validation
- Build dashboard with user context
- Build task list page with empty state
- Implement responsive layouts

### M4: API Client Integration
- Create reusable API client module
- Implement automatic JWT attachment
- Handle 401 responses with redirect
- Add loading and error states

### M5: Testing & Validation
- Validate signup/signin flows
- Test JWT token attachment
- Verify protected route behavior
- Test responsive breakpoints

---

## Post-Design Constitution Re-Check

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. User-Centric Design | Forms with validation, loading states, responsive | ✅ PASS |
| II. Security-First Auth | Better Auth + JWT, env vars, secure storage | ✅ PASS |
| III. Spec-Driven Dev | Plan complete, ready for /sp.tasks | ✅ PASS |
| IV. Data Integrity | N/A for frontend | ✅ N/A |
| V. RESTful API Standards | API client uses proper REST patterns | ✅ PASS |
| VI. Tech Stack Compliance | Next.js 16+, Better Auth, Tailwind | ✅ PASS |

**Final Gate Result**: ✅ ALL PASSED - Ready for task generation

---

## Next Steps

1. Run `/sp.tasks` to generate actionable implementation tasks
2. Execute tasks via `nextjs-ui-generator` and `auth-handler` agents
3. Create PHR for each significant implementation step
