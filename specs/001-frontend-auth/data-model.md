# Data Model: Frontend & Authentication

**Feature**: 001-frontend-auth
**Date**: 2026-02-05

## Overview

This document defines the data entities used in the frontend application. These models represent the client-side view of data and correspond to API response shapes.

## Entities

### User

Represents an authenticated user in the system.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| id | string (UUID) | Unique user identifier | Required, immutable |
| email | string | User's email address | Required, unique, valid email format |
| createdAt | string (ISO 8601) | Account creation timestamp | Required, immutable |

**Source**: Returned from Better Auth session and auth endpoints.

```typescript
interface User {
  id: string;
  email: string;
  createdAt: string;
}
```

### Session

Represents an active authentication session.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| token | string | JWT access token | Required, valid JWT format |
| expiresAt | string (ISO 8601) | Token expiration timestamp | Required, future date |
| user | User | Associated user object | Required |

**Source**: Returned from Better Auth signin and session endpoints.

```typescript
interface Session {
  token: string;
  expiresAt: string;
  user: User;
}
```

### Task

Represents a user's task item.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| id | string (UUID) | Unique task identifier | Required, immutable |
| title | string | Task title/description | Required, max 255 chars |
| completed | boolean | Completion status | Required, default false |
| userId | string (UUID) | Owner user reference | Required, immutable |
| createdAt | string (ISO 8601) | Task creation timestamp | Required, immutable |
| updatedAt | string (ISO 8601) | Last modification timestamp | Required |

**Source**: Returned from task API endpoints.

```typescript
interface Task {
  id: string;
  title: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}
```

### AuthState

Client-side authentication state (not persisted, derived from session).

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| user | User \| null | Current user or null if not authenticated | - |
| isLoading | boolean | Whether auth state is being determined | Default true initially |
| isAuthenticated | boolean | Whether user is authenticated | Derived from user presence |
| error | string \| null | Authentication error message | - |

```typescript
interface AuthState {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  error: string | null;
}
```

## Form Data Models

### SignupFormData

Data collected from signup form.

| Field | Type | Validation | Error Message |
|-------|------|------------|---------------|
| email | string | Valid email format | "Invalid email format" |
| password | string | Min 8 characters | "Password must be at least 8 characters" |

```typescript
interface SignupFormData {
  email: string;
  password: string;
}
```

### SigninFormData

Data collected from signin form.

| Field | Type | Validation | Error Message |
|-------|------|------------|---------------|
| email | string | Valid email format | "Invalid email format" |
| password | string | Required (min 1 char) | "Password is required" |

```typescript
interface SigninFormData {
  email: string;
  password: string;
}
```

## API Response Types

### AuthResponse

Response from signup/signin endpoints.

```typescript
interface AuthResponse {
  user: User;
  session: Session;
}
```

### ErrorResponse

Standard error response from API.

```typescript
interface ErrorResponse {
  error: string;
  message: string;
  statusCode: number;
}
```

### TaskListResponse

Response from task list endpoint.

```typescript
interface TaskListResponse {
  tasks: Task[];
  total: number;
}
```

## State Transitions

### Authentication Flow

```
Initial State: { user: null, isLoading: true, isAuthenticated: false }
       │
       ▼
Check Session ─────────────────┐
       │                       │
       ▼                       ▼
Session Exists           No Session
       │                       │
       ▼                       ▼
{ user: User,            { user: null,
  isLoading: false,        isLoading: false,
  isAuthenticated: true }  isAuthenticated: false }
```

### Sign In Flow

```
Form Submit → Validate → API Call → Success → Update State → Redirect
                │                      │
                ▼                      ▼
           Validation Error       Auth Error
                │                      │
                ▼                      ▼
         Show Field Errors      Show Error Message
```

### Sign Out Flow

```
Click Sign Out → API Call → Clear Session → Redirect to Signin
                    │
                    ▼
              On Error: Force clear local state anyway
```

## Relationships

```
┌─────────┐         ┌─────────┐
│  User   │◄────────│ Session │
└─────────┘   1:1   └─────────┘
     │
     │ 1:N
     ▼
┌─────────┐
│  Task   │
└─────────┘
```

- One User has one active Session
- One User has many Tasks
- Tasks belong to exactly one User (ownership)
