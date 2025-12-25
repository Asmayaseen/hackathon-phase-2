# [Task]: T081
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II - BONUS
# [Subagent]: agents/auth-agent.md

"""
User Ownership Verification MCP Tool

Implements verify_user_ownership for AI agents to validate JWT tokens
and check user ownership of resources.
"""

import logging
import os
from jose import JWTError, jwt
from typing import Any

logger = logging.getLogger(__name__)

# JWT configuration (must match backend)
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", "")
ALGORITHM = "HS256"


async def verify_user_ownership_tool(
    token: str,
    resource_user_id: int
) -> dict[str, Any]:
    """
    Verify user ownership of a resource using JWT token.

    [Subagent]: agents/auth-agent.md

    Args:
        token: JWT token from Authorization header (without "Bearer " prefix)
        resource_user_id: User ID associated with the resource being accessed

    Returns:
        dict: {
            "authorized": bool,
            "user_id": int | None,
            "message": str
        }

    Security:
        - Extracts user_id from JWT "sub" claim
        - Verifies token signature with BETTER_AUTH_SECRET
        - Checks token expiration
        - Compares token user_id with resource_user_id
    """
    logger.info(f"[MCP Tool] verify_user_ownership: resource_user_id={resource_user_id}")

    # Validate configuration
    if not SECRET_KEY:
        logger.error("[MCP Tool] BETTER_AUTH_SECRET not configured")
        return {
            "authorized": False,
            "user_id": None,
            "message": "Server authentication configuration error"
        }

    try:
        # Decode and verify JWT token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        # Extract user_id from "sub" claim
        user_id_str = payload.get("sub")
        if not user_id_str:
            logger.warning("[MCP Tool] Token missing 'sub' claim")
            return {
                "authorized": False,
                "user_id": None,
                "message": "Invalid token payload: missing user_id"
            }

        token_user_id = int(user_id_str)
        logger.info(f"[MCP Tool] Extracted user_id={token_user_id} from token")

        # Verify ownership
        if token_user_id != resource_user_id:
            logger.warning(
                f"[MCP Tool] Ownership mismatch: token_user_id={token_user_id}, "
                f"resource_user_id={resource_user_id}"
            )
            return {
                "authorized": False,
                "user_id": token_user_id,
                "message": "User does not own this resource"
            }

        # Ownership verified
        logger.info(f"[MCP Tool] User ownership verified for user_id={token_user_id}")
        return {
            "authorized": True,
            "user_id": token_user_id,
            "message": "User ownership verified"
        }

    except jwt.ExpiredSignatureError:
        logger.warning("[MCP Tool] Token has expired")
        return {
            "authorized": False,
            "user_id": None,
            "message": "Token has expired"
        }

    except jwt.JWTClaimsError as e:
        logger.warning(f"[MCP Tool] Invalid token claims: {str(e)}")
        return {
            "authorized": False,
            "user_id": None,
            "message": f"Invalid token claims: {str(e)}"
        }

    except JWTError as e:
        logger.warning(f"[MCP Tool] JWT verification failed: {str(e)}")
        return {
            "authorized": False,
            "user_id": None,
            "message": f"Invalid token: {str(e)}"
        }

    except ValueError as e:
        logger.warning(f"[MCP Tool] Invalid user_id format: {str(e)}")
        return {
            "authorized": False,
            "user_id": None,
            "message": "Invalid token: user_id format error"
        }

    except Exception as e:
        logger.error(f"[MCP Tool] Unexpected error: {str(e)}")
        return {
            "authorized": False,
            "user_id": None,
            "message": f"Verification failed: {str(e)}"
        }
