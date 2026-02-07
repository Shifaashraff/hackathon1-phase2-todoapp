# Research: Backend & API

**Feature**: 002-backend-api
**Date**: 2026-02-05
**Status**: Complete

## Research Tasks

### 1. FastAPI Project Structure Best Practices

**Decision**: Use modular structure with routers, models, schemas, middleware separation

**Rationale**:
- Clear separation of concerns
- Easy to test individual components
- Follows FastAPI official recommendations
- Scales well as project grows

**Alternatives Considered**:
- Single file approach - rejected for maintainability
- Domain-driven design - overkill for simple CRUD API

**Implementation Notes**:
```python
# app/main.py - Entry point
from fastapi import FastAPI
from app.routers import tasks
from app.database import init_db

app = FastAPI(title="Todo API", version="1.0.0")
app.include_router(tasks.router, prefix="/api")

@app.on_event("startup")
async def startup():
    await init_db()
```

### 2. SQLModel with Neon PostgreSQL

**Decision**: Use SQLModel with asyncpg driver for async database operations

**Rationale**:
- SQLModel combines SQLAlchemy + Pydantic in one
- asyncpg provides async PostgreSQL support
- Neon requires SSL connections
- Connection pooling handled by Neon serverless driver

**Connection Configuration**:
```python
# app/database.py
from sqlmodel import SQLModel, create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

DATABASE_URL = os.getenv("DATABASE_URL")
# Convert postgres:// to postgresql+asyncpg://
async_url = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")

engine = create_async_engine(async_url, echo=True)
```

### 3. JWT Verification with PyJWT

**Decision**: Use PyJWT library with HS256 algorithm

**Rationale**:
- PyJWT is lightweight and well-maintained
- HS256 matches Better Auth default signing
- Simple to decode and verify tokens
- Handles expiration checking

**Implementation Pattern**:
```python
# app/middleware/auth.py
import jwt
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def verify_jwt(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, settings.BETTER_AUTH_SECRET, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

### 4. User Ownership Enforcement Pattern

**Decision**: Double-check user_id: URL parameter must match JWT token's user_id

**Rationale**:
- Prevents URL manipulation attacks
- Ensures complete user isolation
- Explicit ownership verification in each endpoint

**Implementation Pattern**:
```python
# app/dependencies.py
from fastapi import HTTPException, Depends
from uuid import UUID

async def verify_user_access(
    user_id: UUID,
    current_user: dict = Depends(get_current_user)
) -> UUID:
    token_user_id = current_user.get("sub") or current_user.get("user_id")
    if str(user_id) != str(token_user_id):
        raise HTTPException(
            status_code=403,
            detail="Cannot access other user's resources"
        )
    return user_id
```

### 5. Error Response Standardization

**Decision**: Use consistent JSON error format with error code and message

**Rationale**:
- Frontend can handle errors uniformly
- Debugging is easier with structured errors
- Follows REST API best practices

**Error Response Schema**:
```python
# app/schemas/error.py
from pydantic import BaseModel

class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int

# Usage in exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail if isinstance(exc.detail, str) else "ERROR",
            "message": exc.detail,
            "status_code": exc.status_code
        }
    )
```

### 6. Pydantic Schemas for Validation

**Decision**: Separate schemas for Create, Update, and Read operations

**Rationale**:
- Different validation rules for different operations
- Clear API contract for consumers
- Auto-generated OpenAPI documentation

**Schema Definitions**:
```python
# app/schemas/task.py
from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    completed: Optional[bool] = None

class TaskRead(BaseModel):
    id: UUID
    title: str
    completed: bool
    user_id: UUID
    created_at: datetime
    updated_at: datetime
```

## Dependencies Summary

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | ^0.109.0 | Web framework |
| sqlmodel | ^0.0.14 | ORM (SQLAlchemy + Pydantic) |
| asyncpg | ^0.29.0 | Async PostgreSQL driver |
| pyjwt | ^2.8.0 | JWT decoding/verification |
| uvicorn | ^0.27.0 | ASGI server |
| python-dotenv | ^1.0.0 | Environment variables |

## Environment Variables

```env
# .env
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
BETTER_AUTH_SECRET=your-256-bit-secret-key
```

## Unknowns Resolved

| Unknown | Resolution |
|---------|------------|
| JWT library | PyJWT with HS256 |
| Database driver | asyncpg for async support |
| Error format | Consistent JSON with error/message/status_code |
| User verification | Double-check URL vs token user_id |
| Schema pattern | Separate Create/Update/Read schemas |
