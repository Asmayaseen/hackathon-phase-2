# [Task]: T014
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II
# [Subagent]: agents/auth-agent.md

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from jose import JWTError
from utils.auth import get_user_id_from_token

# HTTP Bearer security scheme
security = HTTPBearer()


async def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)) -> int:
    """
    JWT verification middleware dependency.

    Extracts and verifies JWT token from Authorization header,
    then returns user_id for use in route handlers.

    Implements FR-005, FR-006: JWT token verification and rejection

    Args:
        credentials: HTTP Bearer credentials from Authorization header

    Returns:
        int: User ID extracted from JWT token

    Raises:
        HTTPException: 401 if token is missing, invalid, or expired
    """
    token = credentials.credentials

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization token missing",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        user_id = get_user_id_from_token(token)
        return user_id
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid or expired token: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def verify_user_ownership(path_user_id: int, token_user_id: int) -> None:
    """
    Verify user owns the resource they're accessing.

    Implements FR-015, FR-016: User isolation and 403 Forbidden for unauthorized access

    Args:
        path_user_id: User ID from URL path parameter
        token_user_id: User ID from JWT token

    Raises:
        HTTPException: 403 if user IDs don't match
    """
    if path_user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource"
        )
