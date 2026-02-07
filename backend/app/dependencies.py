from fastapi import HTTPException, Depends, status
from uuid import UUID

from app.middleware.auth import get_current_user_id


async def verify_user_access(
    user_id: UUID,
    current_user_id: UUID = Depends(get_current_user_id)
) -> UUID:
    """
    Verify that the URL user_id matches the authenticated user's ID.

    This prevents users from accessing other users' resources by URL manipulation.

    Returns the verified user_id if access is allowed.
    Raises HTTPException with 403 if user_id doesn't match.
    """
    if str(user_id) != str(current_user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access other user's resources"
        )
    return user_id
