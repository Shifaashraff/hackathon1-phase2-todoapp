# Tasks: Database & Integration

**Input**: Design documents from `/specs/003-database-integration/`
**Prerequisites**: plan.md (✅), spec.md (✅), research.md (✅), data-model.md (✅), contracts/schema.sql (✅)

**Tests**: Integration and validation testing focus - no new implementation required

**Organization**: Tasks are grouped by user story to enable independent validation and testing of each integration scenario.

**Note**: Frontend (001-frontend-auth) and Backend (002-backend-api) are already implemented. Database tables already created. This feature focuses on **validation and integration testing**.

**Status**: ✅ **VALIDATION TASKS DOCUMENTED** - See INTEGRATION_TEST_REPORT.md for execution guide

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different test scenarios, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Include exact verification steps in descriptions

## Path Conventions

- **Frontend**: `frontend/` at repository root
- **Backend**: `backend/` at repository root
- **Tests**: Manual integration tests via UI and API

---

## Phase 1: Setup (Prerequisites Verification)

**Purpose**: Verify all components are ready for integration testing

- [ ] T001 Verify Neon database is accessible at configured DATABASE_URL
- [ ] T002 Verify tasks table exists in Neon with correct schema
- [ ] T003 Verify indexes exist (idx_tasks_user_id, idx_tasks_user_completed)
- [ ] T004 [P] Verify frontend starts successfully on http://localhost:3000
- [ ] T005 [P] Verify backend starts successfully on http://localhost:8000
- [ ] T006 Verify backend health check endpoint returns 200 at /health
- [ ] T007 Verify BETTER_AUTH_SECRET matches in frontend/.env.local and backend/.env
- [ ] T008 Verify Swagger docs accessible at http://localhost:8000/docs

**Checkpoint**: All components running and accessible

---

## Phase 2: User Story 1 - Complete End-to-End Task Creation Flow (Priority: P1) 🎯 MVP

**Goal**: Validate complete flow from frontend to database persistence

**Independent Test**: Sign in via frontend, create task, refresh browser, verify task persists

### Validation for User Story 1

- [ ] T009 [US1] Start frontend and backend servers
- [ ] T010 [US1] Register new user testuser1@example.com via frontend signup page
- [ ] T011 [US1] Verify user redirect to dashboard after successful signup
- [ ] T012 [US1] Navigate to tasks page and verify empty state displays
- [ ] T013 [US1] Create task "Buy groceries" via frontend form
- [ ] T014 [US1] Verify task appears immediately in task list
- [ ] T015 [US1] Refresh browser (F5) and verify task still appears
- [ ] T016 [US1] Query Neon database directly: SELECT * FROM tasks WHERE title = 'Buy groceries'
- [ ] T017 [US1] Verify task exists in database with correct user_id
- [ ] T018 [US1] Verify task has proper timestamps (created_at, updated_at)

**Checkpoint**: Task creation flows from frontend to database and persists

---

## Phase 3: User Story 2 - Data Persistence Across Sessions (Priority: P1)

**Goal**: Validate data survives sign out/sign in cycles

**Independent Test**: Create tasks, sign out, sign in, verify all tasks still present

### Validation for User Story 2

- [ ] T019 [US2] As testuser1, create 3 tasks: "Task A", "Task B", "Task C"
- [ ] T020 [US2] Toggle "Task B" to completed status
- [ ] T021 [US2] Verify all 3 tasks display with correct completion states
- [ ] T022 [US2] Click sign out button and verify redirect to signin page
- [ ] T023 [US2] Sign back in with testuser1@example.com credentials
- [ ] T024 [US2] Navigate to tasks page
- [ ] T025 [US2] Verify all 3 tasks still present with correct states
- [ ] T026 [US2] Verify "Task B" is still marked as completed
- [ ] T027 [US2] Close browser completely, reopen, sign in, verify tasks persist

**Checkpoint**: Data persists across sign out/sign in and browser restarts

---

## Phase 4: User Story 3 - User Data Isolation Verification (Priority: P1)

**Goal**: Validate multi-user concurrent access with complete isolation

**Independent Test**: Create two users with tasks, verify each only sees their own

### Validation for User Story 3

- [ ] T028 [US3] Open incognito/private browser window
- [ ] T029 [US3] Register testuser2@example.com in incognito window
- [ ] T030 [US3] Verify testuser2 sees empty task list (not testuser1's tasks)
- [ ] T031 [US3] As testuser2, create task "Cook dinner"
- [ ] T032 [US3] Switch to original window (testuser1)
- [ ] T033 [US3] Refresh testuser1's task list
- [ ] T034 [US3] Verify testuser1 only sees their 3 tasks (not "Cook dinner")
- [ ] T035 [US3] Query database: SELECT COUNT(*) FROM tasks GROUP BY user_id
- [ ] T036 [US3] Verify each user has correct task count in database
- [ ] T037 [P] [US3] Test cross-user API access: Use testuser1 JWT to access testuser2 tasks endpoint
- [ ] T038 [US3] Verify 403 Forbidden response for cross-user access attempt

**Checkpoint**: Complete user isolation verified at UI, API, and database levels

---

## Phase 5: User Story 4 - Database Connection Resilience (Priority: P2)

**Goal**: Validate error handling for database issues

**Independent Test**: Simulate database issues, verify graceful error handling

### Validation for User Story 4

- [ ] T039 [US4] With backend running, attempt to create task via frontend
- [ ] T040 [US4] Verify error handling if database is slow or timeout occurs
- [ ] T041 [US4] Verify frontend displays user-friendly error (not raw database error)
- [ ] T042 [US4] Verify backend logs error without exposing credentials
- [ ] T043 [US4] After database recovers, verify operations resume normally

**Checkpoint**: Database failures handled gracefully with user-friendly errors

---

## Phase 6: Security Validation

**Purpose**: Verify security measures are working correctly

- [ ] T044 Test SQL injection: Create task with title "'; DROP TABLE tasks; --"
- [ ] T045 Verify task created with literal title (not executed as SQL)
- [ ] T046 Verify tasks table still exists after injection attempt
- [ ] T047 Test invalid JWT token: Send API request with malformed token
- [ ] T048 Verify 401 Unauthorized response for invalid token
- [ ] T049 Test expired JWT: Wait for token expiry, attempt API call
- [ ] T050 Verify 401 response with "Token has expired" message
- [ ] T051 Test missing Authorization header: Send API request without token
- [ ] T052 Verify 401 response for missing authentication

**Checkpoint**: All security measures validated and working

---

## Phase 7: Complete CRUD Operations Validation

**Purpose**: Validate all task operations work end-to-end

- [ ] T053 As testuser1, create task "Test CRUD"
- [ ] T054 Verify task appears in list with completed=false
- [ ] T055 Update task title to "Test CRUD Updated" via frontend
- [ ] T056 Verify updated title persists after refresh
- [ ] T057 Toggle task to completed via checkbox
- [ ] T058 Verify completed=true persists after refresh
- [ ] T059 Toggle task back to incomplete
- [ ] T060 Verify completed=false persists after refresh
- [ ] T061 Delete task via frontend
- [ ] T062 Verify task removed from list
- [ ] T063 Refresh browser and verify task stays deleted
- [ ] T064 Query database to confirm task no longer exists

**Checkpoint**: All CRUD operations persist correctly to database

---

## Phase 8: Documentation & Reporting

**Purpose**: Document test results and create validation report

- [ ] T065 Create integration test report documenting all test results
- [ ] T066 Document any issues found during testing
- [ ] T067 Verify all 8 success criteria from spec.md are met
- [ ] T068 Create deployment checklist for production readiness
- [ ] T069 Document environment variable configuration for deployment

**Checkpoint**: Complete documentation of integration testing results

---

## Dependencies

```text
Phase 1 (Setup Verification)
    │
    ▼
Phase 2 (US1: End-to-End Flow) ─────┐
    │                                │
    ▼                                ▼
Phase 3 (US2: Persistence)    Phase 4 (US3: Isolation)
    │                                │
    └────────────┬───────────────────┘
                 ▼
         Phase 5 (US4: Resilience)
                 │
                 ▼
         Phase 6 (Security Validation)
                 │
                 ▼
         Phase 7 (CRUD Operations)
                 │
                 ▼
         Phase 8 (Documentation)
```

---

## Summary

| Phase | User Story | Tasks | Type |
|-------|------------|-------|------|
| 1 | Setup Verification | 8 | Prerequisites |
| 2 | US1: End-to-End Flow (P1) | 10 | Integration Test |
| 3 | US2: Persistence (P1) | 9 | Integration Test |
| 4 | US3: Isolation (P1) | 11 | Security Test |
| 5 | US4: Resilience (P2) | 5 | Error Test |
| 6 | Security Validation | 9 | Security Test |
| 7 | CRUD Operations | 12 | Integration Test |
| 8 | Documentation | 5 | Reporting |
| **Total** | | **69** | **All Testing** |

**Note**: All tasks are validation/testing tasks. No new code implementation required.

**Testing Approach**:
- Manual testing via frontend UI
- API testing via curl/browser DevTools
- Database verification via Neon SQL Editor
- Multi-user concurrent testing
