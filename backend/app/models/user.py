from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime


class User(SQLModel, table=True):
    """User entity for authentication."""

    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(max_length=255, unique=True, nullable=False, index=True)
    password_hash: str = Field(max_length=255, nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
