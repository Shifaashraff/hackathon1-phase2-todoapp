# Tasks: Frontend & Authentication

**Input**: Design documents from `/specs/001-frontend-auth/`
**Prerequisites**: plan.md (✅), spec.md (✅), research.md (✅), data-model.md (✅), contracts/auth-api.yaml (✅)

**Tests**: Not explicitly requested in spec - tests are OPTIONAL. Implementation tasks only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

**Status**: ✅ **ALL TASKS COMPLETE** (57/57)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `frontend/` at repository root
- App Router structure under `frontend/app/`
- Components under `frontend/components/`
- Utilities under `frontend/lib/`

---

## Phase 1: Setup (Shared Infrastructure) ✅

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Next.js 16+ project with TypeScript in frontend/ directory
- [x] T002 Configure Tailwind CSS with responsive breakpoints in frontend/tailwind.config.js
- [x] T003 [P] Create environment configuration files frontend/.env.example and frontend/.env.local
- [x] T004 [P] Create TypeScript type definitions in frontend/types/index.ts
- [x] T005 [P] Create utility functions module in frontend/lib/utils.ts
- [x] T006 Create root layout with global styles in frontend/app/layout.tsx
- [x] T007 [P] Create landing page redirect in frontend/app/page.tsx

**Checkpoint**: ✅ Next.js project configured with TypeScript and Tailwind CSS

---

## Phase 2: Foundational (Blocking Prerequisites) ✅

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [x] T008 Configure Better Auth client in frontend/lib/auth.ts
- [x] T009 Create API client with JWT attachment in frontend/lib/api.ts
- [x] T010 [P] Create Zod validation schemas in frontend/lib/validations.ts
- [x] T011 Create authentication context and provider in frontend/hooks/useAuth.ts
- [x] T012 Create AuthGuard component for protected routes in frontend/components/auth/AuthGuard.tsx
- [x] T013 Create Next.js middleware for route protection in frontend/middleware.ts

**Checkpoint**: ✅ Auth client configured, API client attaches JWT, middleware redirects work

---

## Phase 3: User Story 1 - User Registration (Priority: P1) 🎯 MVP ✅

**Goal**: New users can create accounts with email/password and receive JWT tokens

**Independent Test**: Navigate to /signup, enter valid credentials, verify account creation and redirect to dashboard

### Implementation for User Story 1

- [x] T014 [P] [US1] Create Button component in frontend/components/ui/Button.tsx
- [x] T015 [P] [US1] Create Input component with validation states in frontend/components/ui/Input.tsx
- [x] T016 [P] [US1] Create Card component for form containers in frontend/components/ui/Card.tsx
- [x] T017 [P] [US1] Create LoadingSpinner component in frontend/components/ui/LoadingSpinner.tsx
- [x] T018 [US1] Create SignupForm component with validation in frontend/components/auth/SignupForm.tsx
- [x] T019 [US1] Create signup page using SignupForm in frontend/app/(auth)/signup/page.tsx
- [x] T020 [US1] Add signup API integration in SignupForm calling POST /api/auth/signup
- [x] T021 [US1] Add error handling for duplicate email (409) and validation errors (400)
- [x] T022 [US1] Add loading state and success redirect to dashboard after signup

**Checkpoint**: ✅ Users can register with email/password, see validation errors, and redirect to dashboard on success

---

## Phase 4: User Story 2 - User Sign In (Priority: P1) 🎯 MVP ✅

**Goal**: Registered users can sign in with credentials and receive JWT tokens

**Independent Test**: Navigate to /signin with existing credentials, verify authentication and redirect to dashboard

### Implementation for User Story 2

- [x] T023 [US2] Create SigninForm component with validation in frontend/components/auth/SigninForm.tsx
- [x] T024 [US2] Create signin page using SigninForm in frontend/app/(auth)/signin/page.tsx
- [x] T025 [US2] Add signin API integration calling POST /api/auth/signin
- [x] T026 [US2] Add error handling for invalid credentials (401) without revealing which field failed
- [x] T027 [US2] Add JWT token storage and redirect to dashboard on success
- [x] T028 [US2] Add redirect logic for authenticated users accessing signin page

**Checkpoint**: ✅ Users can sign in, see generic error for invalid credentials, and redirect to dashboard on success

---

## Phase 5: User Story 3 - Authenticated Dashboard Access (Priority: P2) ✅

**Goal**: Signed-in users see personalized dashboard with user context and navigation

**Independent Test**: Sign in, verify dashboard shows user email, navigation links, and sign-out option

### Implementation for User Story 3

- [x] T029 [P] [US3] Create Header component with user info in frontend/components/layout/Header.tsx
- [x] T030 [P] [US3] Create Navigation component with links in frontend/components/layout/Navigation.tsx
- [x] T031 [US3] Create protected layout wrapper in frontend/app/(protected)/layout.tsx
- [x] T032 [US3] Create dashboard page with user context in frontend/app/(protected)/dashboard/page.tsx
- [x] T033 [US3] Add sign-out functionality calling POST /api/auth/signout
- [x] T034 [US3] Add session clearing and redirect to signin on sign-out
- [x] T035 [US3] Verify AuthGuard redirects unauthenticated users to signin

**Checkpoint**: ✅ Dashboard shows user email, navigation works, sign-out clears session and redirects

---

## Phase 6: User Story 4 - Task List View (Priority: P2) ✅

**Goal**: Signed-in users can view their tasks with completion status and toggle functionality

**Independent Test**: Sign in, navigate to /tasks, verify task list loads (or empty state), toggle completion works

### Implementation for User Story 4

- [x] T036 [P] [US4] Create TaskItem component with toggle in frontend/components/tasks/TaskItem.tsx
- [x] T037 [P] [US4] Create EmptyState component for no tasks in frontend/components/tasks/EmptyState.tsx
- [x] T038 [US4] Create useTasks hook for data fetching in frontend/hooks/useTasks.ts
- [x] T039 [US4] Create TaskList component using useTasks in frontend/components/tasks/TaskList.tsx
- [x] T040 [US4] Create tasks page with TaskList in frontend/app/(protected)/tasks/page.tsx
- [x] T041 [US4] Add task toggle API integration calling PATCH /api/{user_id}/tasks/{id}/complete
- [x] T042 [US4] Add optimistic UI update for task completion toggle
- [x] T043 [US4] Verify AuthGuard redirects unauthenticated users to signin

**Checkpoint**: ✅ Task list displays user's tasks, empty state shows for no tasks, completion toggle works

---

## Phase 7: User Story 5 - Responsive Mobile Experience (Priority: P3) ✅

**Goal**: All pages work correctly on mobile devices with touch-friendly interfaces

**Independent Test**: Access all pages on mobile viewport (≤768px), verify forms, navigation, and tasks work

### Implementation for User Story 5

- [x] T044 [P] [US5] Create MobileMenu component with hamburger in frontend/components/layout/MobileMenu.tsx
- [x] T045 [US5] Add responsive styles to Header component for mobile breakpoints
- [x] T046 [US5] Add responsive styles to SignupForm and SigninForm for touch input
- [x] T047 [US5] Add responsive styles to TaskList for single-column mobile layout
- [x] T048 [US5] Add responsive styles to Dashboard for mobile viewport
- [x] T049 [US5] Test and adjust all form inputs for touch-friendly sizing (min 44px tap targets)

**Checkpoint**: ✅ All pages render correctly on 320px-768px viewports with touch-friendly interactions

---

## Phase 8: Polish & Cross-Cutting Concerns ✅

**Purpose**: Error handling, edge cases, and final polish

- [x] T050 Add session expiry detection and redirect with "session expired" message
- [x] T051 Add network error handling with retry option in API client
- [x] T052 Add loading skeletons for async data fetching states
- [x] T053 Create 404 page in frontend/app/not-found.tsx
- [x] T054 Create error boundary in frontend/app/error.tsx
- [x] T055 Add meta tags and page titles for SEO in each page
- [x] T056 Verify all protected routes redirect correctly when unauthenticated
- [x] T057 Final responsive testing across all breakpoints (320px, 768px, 1024px, 1920px)

**Checkpoint**: ✅ All edge cases handled, error states display properly, responsive design complete

---

## Dependencies

```text
Phase 1 (Setup) ✅
    │
    ▼
Phase 2 (Foundational) ✅ ─── BLOCKING ───┐
    │                                      │
    ▼                                      ▼
Phase 3 (US1: Signup) ✅ ──────────► Phase 4 (US2: Signin) ✅
    │                                      │
    └───────────────┬──────────────────────┘
                    ▼
            Phase 5 (US3: Dashboard) ✅
                    │
                    ▼
            Phase 6 (US4: Tasks) ✅
                    │
                    ▼
            Phase 7 (US5: Mobile) ✅
                    │
                    ▼
            Phase 8 (Polish) ✅
```

---

## Implementation Summary

| Phase | User Story | Tasks | Status |
|-------|------------|-------|--------|
| 1 | Setup | 7 | ✅ Complete |
| 2 | Foundational | 6 | ✅ Complete |
| 3 | US1: Registration (P1) | 9 | ✅ Complete |
| 4 | US2: Sign In (P1) | 6 | ✅ Complete |
| 5 | US3: Dashboard (P2) | 7 | ✅ Complete |
| 6 | US4: Task List (P2) | 8 | ✅ Complete |
| 7 | US5: Mobile (P3) | 6 | ✅ Complete |
| 8 | Polish | 8 | ✅ Complete |
| **Total** | | **57** | ✅ **ALL COMPLETE** |

## Files Created

```
frontend/
├── app/
│   ├── (auth)/
│   │   ├── signin/page.tsx
│   │   └── signup/page.tsx
│   ├── (protected)/
│   │   ├── dashboard/page.tsx
│   │   ├── tasks/page.tsx
│   │   └── layout.tsx
│   ├── error.tsx
│   ├── globals.css
│   ├── layout.tsx
│   ├── not-found.tsx
│   └── page.tsx
├── components/
│   ├── auth/
│   │   ├── AuthGuard.tsx
│   │   ├── SigninForm.tsx
│   │   └── SignupForm.tsx
│   ├── layout/
│   │   ├── Header.tsx
│   │   ├── MobileMenu.tsx
│   │   └── Navigation.tsx
│   ├── tasks/
│   │   ├── EmptyState.tsx
│   │   ├── TaskItem.tsx
│   │   └── TaskList.tsx
│   └── ui/
│       ├── Button.tsx
│       ├── Card.tsx
│       ├── Input.tsx
│       └── LoadingSpinner.tsx
├── hooks/
│   ├── useAuth.ts
│   └── useTasks.ts
├── lib/
│   ├── api.ts
│   ├── auth.ts
│   ├── utils.ts
│   └── validations.ts
├── types/
│   └── index.ts
├── .env.example
├── .env.local
├── .gitignore
├── middleware.ts
├── next.config.js
├── package.json
├── postcss.config.js
├── tailwind.config.js
└── tsconfig.json
```
