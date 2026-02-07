from pydantic import BaseModel, Field, EmailStr
from uuid import UUID
from datetime import datetime


class SignUpRequest(BaseModel):
    """Schema for user signup request."""

    email: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=6, max_length=128)

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123"
            }
        }


class SignInRequest(BaseModel):
    """Schema for user signin request."""

    email: str = Field(..., min_length=3, max_length=255)
    password: str = Field(..., min_length=1, max_length=128)

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123"
            }
        }


class UserRead(BaseModel):
    """Schema for user in response (matches frontend User interface)."""

    id: str
    email: str
    createdAt: str

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "email": "user@example.com",
                "createdAt": "2026-02-05T10:30:00Z"
            }
        }


class SessionResponse(BaseModel):
    """Schema for session in response (matches frontend Session interface)."""

    token: str
    expiresAt: str
    user: UserRead

    class Config:
        json_schema_extra = {
            "example": {
                "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "expiresAt": "2026-02-06T10:30:00Z",
                "user": {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "email": "user@example.com",
                    "createdAt": "2026-02-05T10:30:00Z"
                }
            }
        }


class AuthResponse(BaseModel):
    """Schema for authentication response (signup/signin)."""

    user: UserRead
    session: SessionResponse

    class Config:
        json_schema_extra = {
            "example": {
                "user": {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "email": "user@example.com",
                    "createdAt": "2026-02-05T10:30:00Z"
                },
                "session": {
                    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                    "expiresAt": "2026-02-06T10:30:00Z",
                    "user": {
                        "id": "550e8400-e29b-41d4-a716-446655440000",
                        "email": "user@example.com",
                        "createdAt": "2026-02-05T10:30:00Z"
                    }
                }
            }
        }
