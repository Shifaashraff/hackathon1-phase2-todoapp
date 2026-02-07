# Quickstart: Backend & API

**Feature**: 002-backend-api
**Date**: 2026-02-05

## Prerequisites

- Python 3.11+ installed
- pip package manager
- Access to Neon PostgreSQL database
- BETTER_AUTH_SECRET from frontend configuration

## Setup Steps

### 1. Create Project Directory

```bash
mkdir -p backend/app/{models,schemas,routers,middleware}
mkdir -p backend/tests
cd backend
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
.\venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

Create `requirements.txt`:

```txt
fastapi>=0.109.0
sqlmodel>=0.0.14
asyncpg>=0.29.0
pyjwt>=2.8.0
uvicorn>=0.27.0
python-dotenv>=1.0.0
sqlalchemy[asyncio]>=2.0.0
```

Install packages:

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create `.env` in the backend directory:

```env
# Database
DATABASE_URL=postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require

# Authentication
BETTER_AUTH_SECRET=your-256-bit-secret-key-same-as-frontend
```

Create `.env.example` for documentation:

```env
# Database (required)
DATABASE_URL=

# Authentication (required) - must match frontend BETTER_AUTH_SECRET
BETTER_AUTH_SECRET=
```

### 5. Create Configuration Module

Create `app/config.py`:

```python
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    database_url: str
    better_auth_secret: str

    class Config:
        env_file = ".env"

@lru_cache
def get_settings():
    return Settings()

settings = get_settings()
```

### 6. Create Main Application

Create `app/main.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import tasks
from app.database import init_db

app = FastAPI(
    title="Todo API",
    description="RESTful API for task management",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tasks.router, prefix="/api")

@app.on_event("startup")
async def startup():
    await init_db()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 7. Run Development Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at:
- API: `http://localhost:8000`
- Swagger Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Verification Checklist

- [ ] Virtual environment activated
- [ ] Dependencies installed
- [ ] Environment variables configured
- [ ] Database connection works
- [ ] Server starts without errors
- [ ] Swagger docs accessible at /docs

## Testing the API

### Get JWT Token (from frontend)

First, sign in via the frontend to get a JWT token.

### Test Endpoints with curl

```bash
# Set your token
TOKEN="your-jwt-token"
USER_ID="your-user-id"

# List tasks
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/$USER_ID/tasks

# Create task
curl -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test task"}' \
  http://localhost:8000/api/$USER_ID/tasks

# Get single task
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/$USER_ID/tasks/{task_id}

# Toggle completion
curl -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/$USER_ID/tasks/{task_id}/complete

# Delete task
curl -X DELETE \
  -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/$USER_ID/tasks/{task_id}
```

## Common Issues

### Issue: "ModuleNotFoundError: No module named 'app'"
**Solution**: Run uvicorn from the `backend` directory, not from inside `app/`

### Issue: "Connection refused" to database
**Solution**: Verify DATABASE_URL is correct and Neon database is accessible

### Issue: JWT verification fails
**Solution**: Ensure BETTER_AUTH_SECRET matches the frontend exactly

### Issue: CORS errors from frontend
**Solution**: Verify frontend URL is in the allow_origins list

## Useful Commands

```bash
# Development
uvicorn app.main:app --reload              # Start with auto-reload
uvicorn app.main:app --host 0.0.0.0        # Expose to network

# Testing
pytest                                      # Run all tests
pytest tests/test_tasks.py -v              # Run specific tests

# Dependencies
pip freeze > requirements.txt              # Export dependencies
pip install -r requirements.txt            # Install dependencies
```

## Next Steps

1. Implement JWT verification middleware
2. Create Task model and schemas
3. Implement all CRUD endpoints
4. Add validation and error handling
5. Test with frontend integration
