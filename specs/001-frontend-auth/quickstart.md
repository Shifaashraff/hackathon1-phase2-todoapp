# Quickstart: Frontend & Authentication

**Feature**: 001-frontend-auth
**Date**: 2026-02-05

## Prerequisites

- Node.js 20+ installed
- npm or pnpm package manager
- Git for version control
- Backend API running (or mock server)

## Setup Steps

### 1. Create Next.js Project

```bash
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir=false --import-alias="@/*"
cd frontend
```

### 2. Install Dependencies

```bash
npm install better-auth react-hook-form zod @hookform/resolvers
npm install -D @types/node
```

### 3. Environment Configuration

Create `.env.local` in the frontend directory:

```env
# Authentication
BETTER_AUTH_SECRET=your-256-bit-secret-key-generate-with-openssl

# API
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Generate a secure secret:
```bash
openssl rand -base64 32
```

Create `.env.example` for documentation:

```env
# Authentication (required)
BETTER_AUTH_SECRET=

# API URL (required)
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 4. Project Structure Setup

```bash
# Create directory structure
mkdir -p app/{(auth)/{signin,signup},(protected)/{dashboard,tasks}}
mkdir -p components/{ui,auth,layout,tasks}
mkdir -p lib hooks types
```

### 5. Configure Better Auth

Create `lib/auth.ts`:

```typescript
import { createAuthClient } from 'better-auth/react';

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});

export const { signIn, signUp, signOut, useSession } = authClient;
```

### 6. Create API Client

Create `lib/api.ts`:

```typescript
import { authClient } from './auth';

const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function fetchWithAuth(
  endpoint: string,
  options: RequestInit = {}
): Promise<Response> {
  const session = await authClient.getSession();

  const headers = new Headers(options.headers);
  headers.set('Content-Type', 'application/json');

  if (session?.token) {
    headers.set('Authorization', `Bearer ${session.token}`);
  }

  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    window.location.href = '/signin?expired=true';
    throw new Error('Session expired');
  }

  return response;
}
```

### 7. Run Development Server

```bash
npm run dev
```

Application will be available at `http://localhost:3000`

## Verification Checklist

- [ ] Next.js app starts without errors
- [ ] Tailwind CSS styles are applied
- [ ] Environment variables are loaded
- [ ] Better Auth client is configured
- [ ] API client makes requests with headers

## Common Issues

### Issue: "Module not found: better-auth"
**Solution**: Ensure you installed the package: `npm install better-auth`

### Issue: Environment variables undefined
**Solution**: Restart dev server after adding `.env.local`

### Issue: CORS errors when calling API
**Solution**: Ensure backend has CORS configured for `http://localhost:3000`

## Next Steps

1. Implement authentication pages (signup, signin)
2. Create protected route middleware
3. Build dashboard and task list components
4. Add form validation with Zod schemas
5. Test authentication flow end-to-end

## Useful Commands

```bash
# Development
npm run dev          # Start dev server
npm run build        # Production build
npm run start        # Start production server
npm run lint         # Run ESLint

# Testing (when configured)
npm run test         # Run unit tests
npm run test:e2e     # Run E2E tests
```
