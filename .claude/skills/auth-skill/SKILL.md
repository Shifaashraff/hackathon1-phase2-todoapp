---
name: auth-skill
description: Implement secure authentication flows including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Authentication & Authorization Skill

## Project Context

This project uses **Better Auth** for authentication on the Next.js frontend, issuing **JWT tokens** that are verified by the **FastAPI backend**.

## Authentication Architecture

```
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   Next.js       │      │   Better Auth   │      │   FastAPI       │
│   Frontend      │◄────►│   (JWT Issuer)  │      │   Backend       │
└────────┬────────┘      └─────────────────┘      └────────▲────────┘
         │                                                  │
         │         Authorization: Bearer <token>            │
         └──────────────────────────────────────────────────┘
```

## Instructions

### 1. Better Auth Setup (Frontend - Next.js)

Configure Better Auth in the Next.js application:

```ts
// lib/auth.ts
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  database: {
    provider: "pg", // or use adapter
    url: process.env.DATABASE_URL,
  },
  emailAndPassword: {
    enabled: true,
  },
  session: {
    expiresIn: 60 * 60 * 24 * 7, // 7 days
    updateAge: 60 * 60 * 24, // 1 day
  },
  jwt: {
    enabled: true,
    secret: process.env.BETTER_AUTH_SECRET,
  },
});
```

### 2. JWT Token Flow

**Frontend (on API calls):**
```ts
// Include JWT in API requests
const response = await fetch(`${API_URL}/api/v1/tasks`, {
  headers: {
    "Authorization": `Bearer ${session.token}`,
    "Content-Type": "application/json",
  },
});
```

**Backend (FastAPI verification):**
```python
# app/auth/jwt.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            os.environ["JWT_SECRET"],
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
```

### 3. Protected Routes (Backend)

```python
# app/routers/tasks.py
from fastapi import APIRouter, Depends
from app.auth.jwt import get_current_user

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])

@router.get("/")
async def get_tasks(current_user: dict = Depends(get_current_user)):
    user_id = current_user["sub"]
    # Filter tasks by user_id
    return await task_service.get_user_tasks(user_id)
```

### 4. Signup/Signin Components (Frontend)

```tsx
// app/(auth)/signin/page.tsx
"use client";

import { authClient } from "@/lib/auth-client";

export default function SignInPage() {
  const handleSignIn = async (email: string, password: string) => {
    const result = await authClient.signIn.email({
      email,
      password,
    });
    // Handle result, redirect on success
  };
  // ... form UI
}
```

## Best Practices

- Always hash passwords before storage (Better Auth handles this)
- Use HTTPS only for auth flows in production
- Store JWTs in httpOnly cookies (Better Auth default)
- Use short-lived access tokens (15-60 minutes)
- Implement proper CORS between frontend and backend
- Never log tokens or passwords
- Validate all input to prevent injection attacks

## Security Checklist

- [ ] Better Auth configured with secure session settings
- [ ] JWT secret stored in environment variable
- [ ] Same JWT secret shared between Better Auth and FastAPI
- [ ] CORS configured to allow only frontend origin
- [ ] All protected endpoints use `Depends(get_current_user)`
- [ ] Error messages don't leak sensitive information
- [ ] Rate limiting on auth endpoints

## Environment Variables

**Frontend (.env.local):**
```
BETTER_AUTH_SECRET=<your-256-bit-secret>
BETTER_AUTH_URL=http://localhost:3000
DATABASE_URL=<neon-connection-string>
```

**Backend (.env):**
```
JWT_SECRET=<same-secret-as-BETTER_AUTH_SECRET>
ALLOWED_ORIGINS=http://localhost:3000
```
