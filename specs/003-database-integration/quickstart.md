# Quickstart: Database & Integration Testing

**Feature**: 003-database-integration
**Date**: 2026-02-05

## Prerequisites

- Frontend running on `http://localhost:3000`
- Backend running on `http://localhost:8000`
- Neon database accessible
- BETTER_AUTH_SECRET configured in both frontend and backend

## Integration Testing Guide

### 1. Start Both Servers

**Terminal 1 - Backend**:
```bash
cd backend
source venv/bin/activate  # or .\venv\Scripts\activate on Windows
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Frontend**:
```bash
cd frontend
npm run dev
```

### 2. Verify Backend Health

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### 3. Verify API Documentation

Open in browser: `http://localhost:8000/docs`

Verify all endpoints are listed:
- GET /api/{user_id}/tasks
- POST /api/{user_id}/tasks
- GET /api/{user_id}/tasks/{task_id}
- PUT /api/{user_id}/tasks/{task_id}
- DELETE /api/{user_id}/tasks/{task_id}
- PATCH /api/{user_id}/tasks/{task_id}/complete

### 4. End-to-End Flow Testing

#### Test 1: User Registration & Task Creation

1. Open frontend: `http://localhost:3000`
2. Click "Sign Up"
3. Enter email: `testuser1@example.com`, password: `password123`
4. Verify redirect to dashboard
5. Navigate to "Tasks"
6. Create a task: "Buy groceries"
7. Verify task appears in list

#### Test 2: Data Persistence

1. Refresh the browser (F5)
2. Verify task still appears
3. Sign out
4. Sign back in with same credentials
5. Navigate to "Tasks"
6. Verify task still appears

#### Test 3: User Isolation

1. In a new incognito window, sign up as `testuser2@example.com`
2. Verify testuser2 sees empty task list (not testuser1's tasks)
3. Create a task as testuser2: "Cook dinner"
4. Switch back to first window (testuser1)
5. Verify testuser1 still only sees "Buy groceries"
6. Verify testuser1 does NOT see "Cook dinner"

#### Test 4: Task Operations

As testuser1:
1. Toggle task completion (check the checkbox)
2. Verify task shows as complete
3. Refresh browser
4. Verify completion status persists
5. Update task title
6. Verify updated title persists
7. Delete task
8. Verify task is removed and doesn't reappear

### 5. Database Verification

Use Neon SQL Editor to verify data:

```sql
-- View all users
SELECT id, email, created_at FROM users;

-- View all tasks with owner email
SELECT t.id, t.title, t.completed, u.email as owner
FROM tasks t
JOIN users u ON t.user_id = u.id;

-- Verify user isolation
SELECT
    u.email,
    COUNT(t.id) as task_count
FROM users u
LEFT JOIN tasks t ON u.id = t.user_id
GROUP BY u.email;
```

### 6. Security Testing

#### Test: Cross-User Access Prevention

1. Sign in as testuser1, get JWT token from browser DevTools
2. Get testuser1's user_id from API response
3. Try to access testuser2's tasks using curl:

```bash
TOKEN="testuser1-jwt-token"
USER2_ID="testuser2-uuid"

curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/$USER2_ID/tasks
```

Expected: `403 Forbidden` response

#### Test: Invalid Token Rejection

```bash
curl -H "Authorization: Bearer invalid-token" \
  http://localhost:8000/api/some-uuid/tasks
```

Expected: `401 Unauthorized` response

#### Test: SQL Injection Prevention

Create task with malicious title:
```
Title: '; DROP TABLE tasks; --
```

Verify:
- Task is created with literal title (not executed as SQL)
- Tasks table still exists
- No database errors

### 7. Error Handling Testing

#### Test: Database Unavailable

1. Stop database connection (or use invalid DATABASE_URL temporarily)
2. Try to create a task via frontend
3. Verify user sees error message (not raw database error)
4. Verify backend returns 503 Service Unavailable

#### Test: Connection Timeout

1. Simulate slow query or network delay
2. Verify request times out gracefully
3. Verify error message is user-friendly

## Troubleshooting

### Issue: "Connection refused" to backend
**Solution**: Ensure backend is running on port 8000

### Issue: "CORS error" in browser console
**Solution**: Verify backend CORS allows `http://localhost:3000`

### Issue: Tasks not persisting
**Solution**: Check DATABASE_URL is correct in backend/.env

### Issue: User isolation not working
**Solution**: Verify JWT token contains correct user_id claim

### Issue: 403 errors for own tasks
**Solution**: Ensure BETTER_AUTH_SECRET matches between frontend and backend

## Success Checklist

- [ ] Backend connects to Neon database successfully
- [ ] Frontend can register and sign in users
- [ ] Tasks can be created via frontend
- [ ] Tasks persist after browser refresh
- [ ] Tasks persist after sign out/sign in
- [ ] User A cannot see User B's tasks
- [ ] Task completion toggle works and persists
- [ ] Task deletion works and persists
- [ ] Error messages are user-friendly
- [ ] API documentation accessible at /docs
