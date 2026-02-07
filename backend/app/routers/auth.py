from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
import hashlib
import secrets
import jwt

from app.database import get_session
from app.models.user import User
from app.schemas.auth import (
    SignUpRequest,
    SignInRequest,
    UserRead,
    SessionResponse,
    AuthResponse,
)
from app.config import settings
from app.middleware.auth import get_current_user_id

router = APIRouter(prefix="/auth", tags=["auth"])

# Token expiration time (24 hours)
TOKEN_EXPIRY_HOURS = 24


def hash_password(password: str) -> str:
    """Hash a password using SHA-256 with a salt."""
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}${password_hash}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a password against its hash."""
    try:
        salt, password_hash = stored_hash.split("$")
        computed_hash = hashlib.sha256((password + salt).encode()).hexdigest()
        return secrets.compare_digest(computed_hash, password_hash)
    except ValueError:
        return False


def create_jwt_token(user_id: str, email: str) -> tuple[str, datetime]:
    """Create a JWT token for the user."""
    expires_at = datetime.utcnow() + timedelta(hours=TOKEN_EXPIRY_HOURS)
    payload = {
        "sub": user_id,
        "user_id": user_id,
        "email": email,
        "exp": expires_at,
        "iat": datetime.utcnow(),
    }
    token = jwt.encode(payload, settings.better_auth_secret, algorithm="HS256")
    return token, expires_at


def create_user_read(user: User) -> UserRead:
    """Convert User model to UserRead schema."""
    return UserRead(
        id=str(user.id),
        email=user.email,
        createdAt=user.created_at.isoformat() + "Z",
    )


def create_auth_response(user: User, token: str, expires_at: datetime) -> AuthResponse:
    """Create the full auth response with user and session."""
    user_read = create_user_read(user)
    session = SessionResponse(
        token=token,
        expiresAt=expires_at.isoformat() + "Z",
        user=user_read,
    )
    return AuthResponse(user=user_read, session=session)


@router.post(
    "/signup",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user account",
    responses={
        400: {"description": "Invalid request data"},
        409: {"description": "Email already registered"},
    },
)
async def signup(
    request: SignUpRequest,
    session: AsyncSession = Depends(get_session),
):
    """
    Create a new user account.

    - **email**: User's email address (unique)
    - **password**: User's password (min 6 characters)
    - Returns user data and JWT session token
    """
    # Check if email already exists
    statement = select(User).where(User.email == request.email)
    result = await session.execute(statement)
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user with hashed password
    password_hash = hash_password(request.password)
    user = User(
        email=request.email,
        password_hash=password_hash,
    )

    session.add(user)
    await session.commit()
    await session.refresh(user)

    # Create JWT token
    token, expires_at = create_jwt_token(str(user.id), user.email)

    return create_auth_response(user, token, expires_at)


@router.post(
    "/signin",
    response_model=AuthResponse,
    summary="Sign in to existing account",
    responses={
        400: {"description": "Invalid request data"},
        401: {"description": "Invalid credentials"},
    },
)
async def signin(
    request: SignInRequest,
    session: AsyncSession = Depends(get_session),
):
    """
    Sign in to an existing account.

    - **email**: User's email address
    - **password**: User's password
    - Returns user data and JWT session token
    """
    # Find user by email
    statement = select(User).where(User.email == request.email)
    result = await session.execute(statement)
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # Verify password
    if not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    # Create JWT token
    token, expires_at = create_jwt_token(str(user.id), user.email)

    return create_auth_response(user, token, expires_at)


@router.post(
    "/signout",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Sign out current user",
    responses={
        401: {"description": "Not authenticated"},
    },
)
async def signout(
    current_user_id: str = Depends(get_current_user_id),
):
    """
    Sign out the current user.

    This endpoint invalidates the current session.
    The client should remove the stored token.

    Note: With stateless JWT, actual token invalidation
    requires a token blacklist (not implemented in this version).
    """
    # For stateless JWT, signout is handled client-side
    # by removing the token from storage.
    # A full implementation would add the token to a blacklist.
    return None


@router.get(
    "/session",
    response_model=SessionResponse,
    summary="Get current session",
    responses={
        401: {"description": "Not authenticated or session expired"},
    },
)
async def get_session_info(
    current_user_id: str = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session),
):
    """
    Get the current user's session information.

    - Validates the JWT token
    - Returns current user and session details
    """
    # Get user from database
    user = await session.get(User, current_user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    # Create a new token for the session response
    token, expires_at = create_jwt_token(str(user.id), user.email)
    user_read = create_user_read(user)

    return SessionResponse(
        token=token,
        expiresAt=expires_at.isoformat() + "Z",
        user=user_read,
    )
