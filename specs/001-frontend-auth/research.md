# Research: Frontend & Authentication

**Feature**: 001-frontend-auth
**Date**: 2026-02-05
**Status**: Complete

## Research Tasks

### 1. Better Auth Integration with Next.js 16+

**Decision**: Use Better Auth v1.x with built-in JWT plugin

**Rationale**:
- Better Auth is the constitution-mandated authentication library
- Native support for Next.js App Router
- Built-in JWT plugin for token generation
- TypeScript-first with excellent type safety
- Handles session management automatically

**Alternatives Considered**:
- NextAuth.js - More established but requires more configuration for JWT
- Clerk - Third-party service, not self-hosted
- Auth0 - External dependency, cost implications

**Implementation Notes**:
```typescript
// lib/auth.ts - Client configuration
import { createAuthClient } from 'better-auth/react';

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});

export const { signIn, signUp, signOut, useSession } = authClient;
```

### 2. JWT Token Storage Strategy

**Decision**: Use httpOnly cookies (Better Auth default) with localStorage fallback

**Rationale**:
- httpOnly cookies prevent XSS attacks on token
- Better Auth handles cookie management automatically
- Fallback to localStorage only if cookies disabled
- Automatic token refresh handled by library

**Security Considerations**:
- CSRF protection via SameSite=Strict
- Secure flag for HTTPS-only transmission
- Token expiry set to 24 hours (constitution default)

### 3. Protected Route Implementation

**Decision**: Use middleware + AuthGuard component pattern

**Rationale**:
- Next.js middleware handles server-side redirects
- AuthGuard component provides client-side protection
- Dual-layer ensures no unauthorized access
- Better UX with immediate redirects

**Implementation Pattern**:
```typescript
// middleware.ts
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

const protectedRoutes = ['/dashboard', '/tasks'];
const authRoutes = ['/signin', '/signup'];

export function middleware(request: NextRequest) {
  const token = request.cookies.get('session_token');
  const isProtectedRoute = protectedRoutes.some(route =>
    request.nextUrl.pathname.startsWith(route)
  );
  const isAuthRoute = authRoutes.some(route =>
    request.nextUrl.pathname.startsWith(route)
  );

  if (isProtectedRoute && !token) {
    return NextResponse.redirect(new URL('/signin', request.url));
  }

  if (isAuthRoute && token) {
    return NextResponse.redirect(new URL('/dashboard', request.url));
  }

  return NextResponse.next();
}
```

### 4. API Client with Automatic JWT Attachment

**Decision**: Custom fetch wrapper with interceptor pattern

**Rationale**:
- Lightweight, no external dependencies
- Full control over request/response handling
- Easy to add retry logic and error handling
- Works with Better Auth session management

**Implementation Pattern**:
```typescript
// lib/api.ts
import { authClient } from './auth';

export async function fetchWithAuth(
  url: string,
  options: RequestInit = {}
): Promise<Response> {
  const session = await authClient.getSession();

  const headers = new Headers(options.headers);
  headers.set('Content-Type', 'application/json');

  if (session?.token) {
    headers.set('Authorization', `Bearer ${session.token}`);
  }

  const response = await fetch(url, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    // Token expired or invalid - redirect to signin
    window.location.href = '/signin?expired=true';
    throw new Error('Unauthorized');
  }

  return response;
}
```

### 5. Form Validation Strategy

**Decision**: React Hook Form + Zod for type-safe validation

**Rationale**:
- React Hook Form: Minimal re-renders, excellent performance
- Zod: TypeScript-native schema validation
- Shared schemas between frontend validation and type definitions
- Easy to show inline validation errors

**Validation Schemas**:
```typescript
// lib/validations.ts
import { z } from 'zod';

export const signupSchema = z.object({
  email: z.string().email('Invalid email format'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
});

export const signinSchema = z.object({
  email: z.string().email('Invalid email format'),
  password: z.string().min(1, 'Password is required'),
});

export type SignupInput = z.infer<typeof signupSchema>;
export type SigninInput = z.infer<typeof signinSchema>;
```

### 6. Responsive Design Approach

**Decision**: Tailwind CSS with mobile-first breakpoints

**Rationale**:
- Utility-first enables rapid responsive development
- Built-in breakpoints: sm (640px), md (768px), lg (1024px), xl (1280px)
- Mobile-first approach matches spec requirements (320px minimum)
- No custom CSS required for most responsive behaviors

**Breakpoint Strategy**:
- Base styles: Mobile (320px-639px)
- `sm:` Small tablets (640px-767px)
- `md:` Tablets (768px-1023px)
- `lg:` Desktop (1024px-1279px)
- `xl:` Large desktop (1280px+)

### 7. State Management for Auth

**Decision**: React Context + useReducer for auth state

**Rationale**:
- Auth state is global but simple (user, loading, error)
- No need for Redux or Zustand complexity
- Better Auth provides session hook
- Context prevents prop drilling

**State Shape**:
```typescript
interface AuthState {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
}
```

## Dependencies Summary

| Package | Version | Purpose |
|---------|---------|---------|
| next | ^16.0.0 | React framework |
| react | ^19.0.0 | UI library |
| better-auth | ^1.0.0 | Authentication |
| tailwindcss | ^3.4.0 | Styling |
| react-hook-form | ^7.50.0 | Form handling |
| zod | ^3.22.0 | Validation |
| @hookform/resolvers | ^3.3.0 | Zod + RHF integration |

## Environment Variables

```env
# .env.local
BETTER_AUTH_SECRET=your-256-bit-secret-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Unknowns Resolved

| Unknown | Resolution |
|---------|------------|
| JWT storage method | httpOnly cookies (Better Auth default) |
| Form library choice | React Hook Form + Zod |
| Styling approach | Tailwind CSS mobile-first |
| State management | React Context (no external library) |
| API client pattern | Custom fetch wrapper |
