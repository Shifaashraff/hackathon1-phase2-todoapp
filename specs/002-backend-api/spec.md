# Feature Specification: Backend & API

**Feature Branch**: `002-backend-api`
**Created**: 2026-02-05
**Status**: Draft
**Input**: User description: "Implement RESTful API endpoints for task management with JWT verification and user isolation"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - List User Tasks (Priority: P1)

An authenticated user wants to retrieve all their tasks through the API. The system must verify their identity and return only tasks belonging to that user.

**Why this priority**: This is the most common API operation - users need to see their tasks before performing any other action.

**Independent Test**: Can be fully tested by sending an authenticated GET request and verifying the response contains only the requesting user's tasks.

**Acceptance Scenarios**:

1. **Given** an authenticated user with tasks, **When** they request GET /api/{user_id}/tasks, **Then** the system returns a list of all their tasks with 200 status.
2. **Given** an authenticated user with no tasks, **When** they request GET /api/{user_id}/tasks, **Then** the system returns an empty list with 200 status.
3. **Given** an unauthenticated request, **When** they request GET /api/{user_id}/tasks, **Then** the system returns 401 Unauthorized.
4. **Given** an authenticated user, **When** they request tasks for a different user_id, **Then** the system returns 403 Forbidden.

---

### User Story 2 - Create New Task (Priority: P1)

An authenticated user wants to create a new task through the API. The system must validate the input, associate the task with the user, and persist it.

**Why this priority**: Task creation is essential for the application to have value - users must be able to add new tasks.

**Independent Test**: Can be fully tested by sending an authenticated POST request with valid task data and verifying the task is created and returned.

**Acceptance Scenarios**:

1. **Given** an authenticated user, **When** they POST /api/{user_id}/tasks with valid title, **Then** the system creates the task and returns it with 201 status.
2. **Given** an authenticated user, **When** they POST /api/{user_id}/tasks with empty title, **Then** the system returns 400 Bad Request with validation error.
3. **Given** an authenticated user, **When** they POST /api/{user_id}/tasks for a different user_id, **Then** the system returns 403 Forbidden.
4. **Given** an unauthenticated request, **When** they POST /api/{user_id}/tasks, **Then** the system returns 401 Unauthorized.

---

### User Story 3 - Update Existing Task (Priority: P2)

An authenticated user wants to update an existing task's details. The system must verify ownership and apply the changes.

**Why this priority**: Editing tasks is important but secondary to viewing and creating them.

**Independent Test**: Can be fully tested by sending an authenticated PUT request with updated data and verifying the changes are persisted.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an existing task, **When** they PUT /api/{user_id}/tasks/{id} with updated data, **Then** the system updates the task and returns it with 200 status.
2. **Given** an authenticated user, **When** they PUT /api/{user_id}/tasks/{id} for a non-existent task, **Then** the system returns 404 Not Found.
3. **Given** an authenticated user, **When** they PUT /api/{user_id}/tasks/{id} for another user's task, **Then** the system returns 403 Forbidden.
4. **Given** an authenticated user, **When** they PUT /api/{user_id}/tasks/{id} with invalid data, **Then** the system returns 400 Bad Request.

---

### User Story 4 - Toggle Task Completion (Priority: P2)

An authenticated user wants to quickly toggle a task's completion status without updating other fields.

**Why this priority**: This is a high-frequency operation that enables quick task management.

**Independent Test**: Can be fully tested by sending PATCH requests and verifying the completed status toggles each time.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an incomplete task, **When** they PATCH /api/{user_id}/tasks/{id}/complete, **Then** the task is marked complete and returned with 200 status.
2. **Given** an authenticated user with a complete task, **When** they PATCH /api/{user_id}/tasks/{id}/complete, **Then** the task is marked incomplete and returned with 200 status.
3. **Given** an authenticated user, **When** they PATCH a non-existent task, **Then** the system returns 404 Not Found.
4. **Given** an authenticated user, **When** they PATCH another user's task, **Then** the system returns 403 Forbidden.

---

### User Story 5 - Delete Task (Priority: P2)

An authenticated user wants to permanently remove a task they no longer need.

**Why this priority**: Deletion is less common but necessary for task management hygiene.

**Independent Test**: Can be fully tested by sending an authenticated DELETE request and verifying the task is removed.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an existing task, **When** they DELETE /api/{user_id}/tasks/{id}, **Then** the task is removed and system returns 204 No Content.
2. **Given** an authenticated user, **When** they DELETE a non-existent task, **Then** the system returns 404 Not Found.
3. **Given** an authenticated user, **When** they DELETE another user's task, **Then** the system returns 403 Forbidden.
4. **Given** an unauthenticated request, **When** they DELETE /api/{user_id}/tasks/{id}, **Then** the system returns 401 Unauthorized.

---

### User Story 6 - Get Single Task (Priority: P3)

An authenticated user wants to retrieve details of a specific task by ID.

**Why this priority**: Less common than listing all tasks, but useful for deep-linking or task detail views.

**Independent Test**: Can be fully tested by sending an authenticated GET request with task ID and verifying the correct task is returned.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an existing task, **When** they GET /api/{user_id}/tasks/{id}, **Then** the system returns the task with 200 status.
2. **Given** an authenticated user, **When** they GET a non-existent task, **Then** the system returns 404 Not Found.
3. **Given** an authenticated user, **When** they GET another user's task, **Then** the system returns 403 Forbidden.

---

### Edge Cases

- What happens when JWT token is malformed? → System returns 401 Unauthorized with "Invalid token" message
- What happens when JWT token is expired? → System returns 401 Unauthorized with "Token expired" message
- What happens when user_id in URL doesn't match token's user_id? → System returns 403 Forbidden
- What happens when task title exceeds maximum length? → System returns 400 Bad Request with validation error
- What happens when database is unavailable? → System returns 503 Service Unavailable
- What happens when request body is malformed JSON? → System returns 400 Bad Request

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST verify JWT tokens in Authorization header before processing requests
- **FR-002**: System MUST extract user identity from validated JWT tokens
- **FR-003**: System MUST reject requests without valid JWT with 401 Unauthorized
- **FR-004**: System MUST reject requests where URL user_id doesn't match authenticated user with 403 Forbidden
- **FR-005**: System MUST provide GET /api/{user_id}/tasks endpoint to list all user's tasks
- **FR-006**: System MUST provide POST /api/{user_id}/tasks endpoint to create new tasks
- **FR-007**: System MUST provide GET /api/{user_id}/tasks/{id} endpoint to retrieve single task
- **FR-008**: System MUST provide PUT /api/{user_id}/tasks/{id} endpoint to update task
- **FR-009**: System MUST provide DELETE /api/{user_id}/tasks/{id} endpoint to remove task
- **FR-010**: System MUST provide PATCH /api/{user_id}/tasks/{id}/complete endpoint to toggle completion
- **FR-011**: System MUST validate task title is non-empty and under 255 characters
- **FR-012**: System MUST return 404 Not Found for non-existent task operations
- **FR-013**: System MUST filter all task queries by authenticated user_id
- **FR-014**: System MUST return consistent JSON response format for all endpoints
- **FR-015**: System MUST include proper error messages in error responses
- **FR-016**: System MUST generate automatic API documentation (OpenAPI/Swagger)
- **FR-017**: System MUST use BETTER_AUTH_SECRET environment variable for JWT verification

### Key Entities

- **Task**: Represents a user's task item
  - id: Unique identifier (UUID)
  - title: Task description (string, max 255 characters)
  - completed: Completion status (boolean, default false)
  - user_id: Owner reference (UUID, foreign key to users)
  - created_at: Creation timestamp
  - updated_at: Last modification timestamp

- **User**: Represents an authenticated user (reference only - managed by auth system)
  - id: Unique identifier (UUID)
  - email: User's email address

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All API endpoints respond within 500ms under normal load
- **SC-002**: 100% of requests without valid JWT are rejected with 401
- **SC-003**: 100% of cross-user access attempts are rejected with 403
- **SC-004**: System handles 100 concurrent requests without errors
- **SC-005**: API documentation is automatically generated and accessible
- **SC-006**: All CRUD operations correctly persist and retrieve data
- **SC-007**: Error responses include actionable error messages
- **SC-008**: Task operations are immediately reflected in subsequent queries

## Assumptions

- JWT tokens are signed using HS256 algorithm with BETTER_AUTH_SECRET
- User records are managed by the authentication system (not this feature)
- Database connection is configured via DATABASE_URL environment variable
- Tasks belong to exactly one user (no sharing)
- Task IDs are UUIDs generated server-side
- All timestamps are stored in UTC
- Maximum concurrent users per deployment: 1000

## Out of Scope

- User registration/authentication endpoints (handled by auth feature)
- Task sharing between users
- Task categories or tags
- Task due dates or priorities (can be added in future iteration)
- Bulk task operations
- Task search/filtering beyond user ownership
- Rate limiting (can be added later)
- API versioning
