# Auth Agent Subagent Specification

**[Task]**: T077
**[Spec]**: specs/001-phase-ii-web-app/spec.md
**[Phase]**: Hackathon II Phase II - BONUS

## Purpose

Reusable intelligence specification for JWT verification, user ownership validation, and authentication security patterns. This subagent provides authoritative guidance for AI agents and developers implementing authentication and authorization features.

## When to Use

Use this subagent when:
- Implementing JWT token verification middleware
- Validating user ownership of resources
- Protecting API routes with authentication
- Handling authentication errors and token expiry
- Implementing user isolation and data privacy
- Integrating Better Auth with backend services

## Parameters

### JWT Token Verification

**Verify Token**:
```python
token: str  # JWT token from Authorization header
expected_format: str = "Bearer <token>"
```

**Extract User ID from Token**:
```python
token: str  # JWT token
algorithm: str = "HS256"  # JWT algorithm
secret_key: str  # BETTER_AUTH_SECRET from env
```

**Verify User Ownership**:
```python
path_user_id: int  # User ID from URL path parameter
token_user_id: int  # User ID extracted from verified JWT
```

## Return Values

**JWT Payload**:
```json
{
  "sub": "123",
  "email": "user@example.com",
  "exp": 1735200000,
  "iat": 1735113600
}
```

**User ID Extraction**:
```python
user_id: int  # Extracted from JWT "sub" claim
```

**Ownership Verification**:
```python
None  # Raises HTTPException on failure, returns None on success
```

## Error Handling

### Common Authentication Errors

**401 Unauthorized - Missing Token**:
```python
# No Authorization header present
HTTPException(
    status_code=401,
    detail="Authorization token missing"
)
```
- **Cause**: Client didn't send Authorization header
- **Resolution**: Redirect to login, prompt user to authenticate

**401 Unauthorized - Invalid Token Format**:
```python
# Authorization header doesn't match "Bearer <token>"
HTTPException(
    status_code=401,
    detail="Invalid authorization header format. Expected: Bearer <token>"
)
```
- **Cause**: Header format incorrect (missing "Bearer", malformed)
- **Resolution**: Fix client token injection logic

**401 Unauthorized - Expired Token**:
```python
# JWT exp claim is in the past
HTTPException(
    status_code=401,
    detail="Token has expired"
)
```
- **Cause**: Token older than JWT_EXPIRATION_SECONDS (default 86400 = 24h)
- **Resolution**: Redirect to login, request new token

**401 Unauthorized - Invalid Signature**:
```python
# JWT signature doesn't match secret
HTTPException(
    status_code=401,
    detail="Invalid token signature"
)
```
- **Cause**: Token tampered with, wrong secret key, token from different environment
- **Resolution**: Clear token, redirect to login

**403 Forbidden - User Ownership Mismatch**:
```python
# path_user_id != token_user_id
HTTPException(
    status_code=403,
    detail="You do not have permission to access this resource"
)
```
- **Cause**: User trying to access another user's data (e.g., /api/456/tasks when token has user_id=123)
- **Resolution**: Enforce user isolation, log potential security violation

**500 Internal Server Error - Missing Secret**:
```python
# BETTER_AUTH_SECRET not in environment
HTTPException(
    status_code=500,
    detail="Server authentication configuration error"
)
```
- **Cause**: Missing or empty BETTER_AUTH_SECRET in .env
- **Resolution**: Set environment variable, restart server

## Integration Examples

### Backend Middleware (FastAPI)

```python
# [Subagent]: agents/auth-agent.md
# [File]: backend/middleware/jwt.py

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizentials
from jose import JWTError, jwt
import os

security = HTTPBearer()
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
ALGORITHM = "HS256"

async def get_current_user_id(
    credentials: HTTPAuthCredentials = Depends(security)
) -> int:
    """
    Extract and verify user_id from JWT token.

    Args:
        credentials: HTTP Bearer credentials from Authorization header

    Returns:
        int: User ID from JWT "sub" claim

    Raises:
        HTTPException: 401 if token missing, invalid, or expired
    """
    token = credentials.credentials

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization token missing"
        )

    try:
        # Decode and verify JWT
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id_str: str = payload.get("sub")

        if user_id_str is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )

        return int(user_id_str)

    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid or expired token: {str(e)}"
        )


async def verify_user_ownership(
    path_user_id: int,
    token_user_id: int
) -> None:
    """
    Verify that the user from JWT token owns the resource in the path.

    Args:
        path_user_id: User ID from URL path parameter (/api/{user_id}/...)
        token_user_id: User ID extracted from verified JWT token

    Raises:
        HTTPException: 403 if user_id mismatch (user trying to access other user's data)
    """
    if path_user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource"
        )
```

### Protected Route Example (FastAPI)

```python
# [Subagent]: agents/auth-agent.md
# [File]: backend/routes/tasks.py

from fastapi import APIRouter, Depends
from middleware.jwt import get_current_user_id, verify_user_ownership

router = APIRouter(prefix="/api/{user_id}/tasks", tags=["Tasks"])

@router.get("")
async def list_tasks(
    user_id: int,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    """
    List tasks with user isolation enforcement.

    Security:
    - get_current_user_id: Verifies JWT token and extracts user_id
    - verify_user_ownership: Ensures path user_id matches token user_id
    - Query filter: WHERE user_id = current_user_id (never trust path parameter)
    """
    # Verify user owns this resource (FR-015: User Isolation)
    await verify_user_ownership(user_id, current_user_id)

    # CRITICAL: Always filter by token user_id, not path user_id
    query = select(Task).where(Task.user_id == current_user_id)
    result = await session.exec(query)

    return result.all()
```

### MCP Tool Example

```python
# [Subagent]: agents/auth-agent.md
# [MCP Tool]: verify_user_ownership

async def verify_user_ownership_tool(
    token: str,
    resource_user_id: int
) -> dict:
    """
    MCP tool for verifying user ownership of a resource.

    Args:
        token: JWT token from client
        resource_user_id: User ID associated with the resource

    Returns:
        dict: {
            "authorized": bool,
            "user_id": int,
            "message": str
        }
    """
    try:
        # Extract user_id from token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        token_user_id = int(payload.get("sub"))

        # Check ownership
        if token_user_id != resource_user_id:
            return {
                "authorized": False,
                "user_id": token_user_id,
                "message": "User does not own this resource"
            }

        return {
            "authorized": True,
            "user_id": token_user_id,
            "message": "User ownership verified"
        }

    except JWTError as e:
        return {
            "authorized": False,
            "user_id": None,
            "message": f"Invalid token: {str(e)}"
        }
```

### Frontend Integration (React/Next.js)

```typescript
// [Subagent]: agents/auth-agent.md
// [File]: frontend/lib/api.ts

import axios from 'axios';

const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});

// Request interceptor: Inject JWT token
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth_token');

  if (token && config.headers) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  return config;
});

// Response interceptor: Handle 401 errors
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid - clear and redirect to login
      localStorage.removeItem('auth_token');
      localStorage.removeItem('user_id');
      localStorage.removeItem('user_email');
      window.location.href = '/login';
    }

    if (error.response?.status === 403) {
      // User tried to access forbidden resource
      alert("You don't have permission to access this resource");
    }

    return Promise.reject(error);
  }
);
```

## Best Practices

1. **Always extract user_id from JWT**: Never trust client-provided user_id from path, query, or body
2. **Verify ownership before queries**: Call `verify_user_ownership()` before any database operation
3. **Filter queries by token user_id**: Use `WHERE user_id = current_user_id` (from token, not path)
4. **Use HTTPBearer security**: FastAPI dependency for automatic Authorization header extraction
5. **Handle token expiry gracefully**: Return 401 with clear message, frontend redirects to login
6. **Log security violations**: Log 403 errors (potential attack attempts) for monitoring
7. **Environment-based secrets**: Load BETTER_AUTH_SECRET from .env, never hardcode
8. **Token rotation**: Implement token refresh mechanism for production (out of scope for hackathon)

## Security Considerations

### Critical Security Rules

**User Isolation**:
- Every database query MUST filter by `user_id` from verified JWT token
- Path parameters like `/api/{user_id}/tasks` are for routing only - always verify ownership
- Never expose data from other users, even in error messages

**Token Security**:
- Store BETTER_AUTH_SECRET as environment variable, never in code
- Use same secret for frontend (Better Auth) and backend (JWT verification)
- Token expiry set to 86400 seconds (24 hours) - adjust based on security needs
- Clear tokens on logout (frontend localStorage.removeItem)

**Attack Prevention**:
- **Path Traversal**: Always call `verify_user_ownership(path_user_id, token_user_id)`
- **Token Replay**: Tokens are stateless but expire after 24h
- **SQL Injection**: Use SQLModel parameterized queries (handled by ORM)
- **CORS**: Only allow trusted origins (localhost:3000, production frontend URL)

**Error Messages**:
- 401: Generic "Invalid or expired token" (don't reveal why token failed)
- 403: "You do not have permission" (don't reveal resource existence)
- 500: "Server error" (don't expose internal details to client)

**Logging and Monitoring**:
- Log all 401 errors (authentication failures)
- Log all 403 errors (authorization failures - potential attacks)
- Monitor for patterns (many 403s from same IP = attack)
- Include user_id, endpoint, and timestamp in logs

## JWT Token Structure

### Header
```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

### Payload (Claims)
```json
{
  "sub": "123",
  "email": "user@example.com",
  "exp": 1735200000,
  "iat": 1735113600
}
```

**Required Claims**:
- `sub` (subject): User ID as string (convert to int when extracting)
- `email`: User email for display purposes
- `exp` (expiration): Unix timestamp when token expires
- `iat` (issued at): Unix timestamp when token was created

### Signature
```
HMACSHA256(
  base64UrlEncode(header) + "." + base64UrlEncode(payload),
  BETTER_AUTH_SECRET
)
```

## Performance Tips

- **Token verification is fast**: JWT verification is cryptographic operation, ~0.1ms overhead
- **Cache user data**: After verifying token once per request, cache user_id in request context
- **Avoid redundant checks**: Call `verify_user_ownership()` once per route, not in every helper
- **Use FastAPI dependencies**: Dependency injection caches results within same request

## Related Subagents

- **task-manager-agent.md**: Uses this agent for user ownership checks on all CRUD operations
- **MCP server tools**: `verify_user_ownership`, `get_user_id_from_token`

## Testing Checklist

- [ ] Valid token returns user_id correctly
- [ ] Expired token returns 401
- [ ] Missing Authorization header returns 401
- [ ] Invalid token signature returns 401
- [ ] Ownership verification blocks cross-user access (403)
- [ ] Frontend clears token and redirects on 401
- [ ] All routes filter queries by token user_id (not path user_id)

## Version

Version: 1.0.0
Created: 2025-12-25
Author: Asma Yaseen
