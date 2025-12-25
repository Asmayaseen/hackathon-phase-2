# Auth Agent

**Version**: 1.0.0
**Created**: 2025-12-25
**Author**: Asma Yaseen
**Type**: Reusable Intelligence (Subagent)
**Bonus Points**: +200 (Reusable Intelligence)

---

## Purpose

Handles **JWT verification** and **user ownership validation** for ALL authenticated API endpoints. This subagent ensures consistent security across the application by enforcing user isolation at every request.

---

## When to Use

Use this subagent for:

- ✅ **ANY** API endpoint that requires authentication
- ✅ **backend/middleware/jwt.py** - JWT verification middleware
- ✅ **backend/routes/tasks.py** - Task API endpoints
- ✅ **backend/routes/auth.py** - Authentication endpoints (login, logout)
- ✅ **mcp-server/tools/auth_verify.py** - MCP tools for AI agents

**Trigger Conditions**:
- User makes API request with `Authorization: Bearer <token>` header
- Backend needs to verify user identity
- Backend needs to check if user owns a resource
- MCP server needs to validate user permissions

---

## Capabilities

### 1. Verify JWT Token
**Operation**: `verify_jwt(token: str) -> str`

**Input**:
```python
{
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiYXV0aF91c2VyXzEyMyIsImV4cCI6MTcwMzQ5NjAwMH0.ABC123"
}
```

**Output**:
```python
"auth_user_123"  # Extracted user_id from token
```

**Algorithm**:
```python
import jwt
from fastapi import HTTPException, Header

def verify_jwt(authorization: str = Header(None)) -> str:
    """
    Verify JWT token and extract user_id.
    Used as FastAPI dependency in all authenticated routes.
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header format")

    token = authorization.replace("Bearer ", "")

    try:
        # Decode JWT using BETTER_AUTH_SECRET
        payload = jwt.decode(
            token,
            os.getenv("BETTER_AUTH_SECRET"),
            algorithms=["HS256"]
        )

        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token payload")

        return user_id

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

**Security**:
- Shared secret `BETTER_AUTH_SECRET` MUST match frontend Better Auth config
- Token expiry checked automatically (7 days default)
- Returns 401 Unauthorized for invalid/expired tokens

---

### 2. Verify User Ownership
**Operation**: `verify_user_ownership(user_id: str, resource_id: int, resource_type: str) -> bool`

**Purpose**: Check if user owns a specific resource (task, conversation, etc.)

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "resource_id": 5,            # Task ID
    "resource_type": "task"      # "task" | "conversation" | "message"
}
```

**Output**:
```python
True  # User owns the resource
# OR
False  # User does NOT own the resource
```

**Algorithm**:
```python
from sqlmodel import Session, select
from models import Task

async def verify_user_ownership(
    user_id: str,
    resource_id: int,
    resource_type: str,
    session: Session
) -> bool:
    """
    Verify user owns the resource.
    Raises HTTPException(403) if not owned.
    """
    if resource_type == "task":
        task = session.exec(
            select(Task).where(Task.id == resource_id, Task.user_id == user_id)
        ).first()
        if not task:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this task"
            )
        return True

    # Add other resource types (conversation, message) in Phase III
    raise HTTPException(status_code=400, detail="Invalid resource type")
```

---

### 3. Match User ID
**Operation**: `match_user_id(url_user_id: str, token_user_id: str) -> None`

**Purpose**: Ensure `user_id` in URL matches `user_id` from JWT token

**Input**:
```python
{
    "url_user_id": "auth_user_123",     # From URL path /api/{user_id}/tasks
    "token_user_id": "auth_user_123"    # From JWT token
}
```

**Output**:
```python
None  # Success (user_id matches)
# OR
HTTPException(403, "Forbidden")  # user_id mismatch
```

**Algorithm**:
```python
def match_user_id(url_user_id: str, token_user_id: str) -> None:
    """
    Verify URL user_id matches JWT user_id.
    Prevents user A from accessing user B's resources.
    """
    if url_user_id != token_user_id:
        raise HTTPException(
            status_code=403,
            detail="You cannot access another user's resources"
        )
```

**Why Needed**:
- URL path includes `user_id`: `/api/{user_id}/tasks`
- Malicious user could try: `/api/another_user_123/tasks` with their own JWT
- This check prevents cross-user access

---

## Backend Integration

### File: `backend/middleware/jwt.py`

```python
# [Task]: T-012
# [From]: specs/phase-ii-web-app/spec.md §3.1
# [Subagent]: agents/auth-agent.md
# [Author]: Asma Yaseen

import os
import jwt
from fastapi import HTTPException, Header
from typing import Optional

def verify_jwt(authorization: str = Header(None)) -> str:
    """
    JWT verification middleware.
    Returns user_id from token or raises 401.
    """
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Missing authorization header"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header format"
        )

    token = authorization.replace("Bearer ", "")

    try:
        payload = jwt.decode(
            token,
            os.getenv("BETTER_AUTH_SECRET"),
            algorithms=["HS256"]
        )

        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid token payload"
            )

        return user_id

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
```

---

### File: `backend/routes/tasks.py` (Usage Example)

```python
# [Task]: T-015
# [From]: specs/phase-ii-web-app/spec.md §2.1
# [Subagent]: agents/task-manager-agent.md (primary)
# [Subagent]: agents/auth-agent.md (JWT verification)
# [Author]: Asma Yaseen

from fastapi import APIRouter, Depends, HTTPException
from middleware.jwt import verify_jwt
from agents.task_manager import TaskManagerAgent

router = APIRouter()

@router.post("/api/{user_id}/tasks")
async def create_task(
    user_id: str,                        # From URL path
    task: TaskCreate,
    token_user_id: str = Depends(verify_jwt)  # From JWT token (auth-agent.md)
):
    # Auth Agent: Verify URL user_id matches JWT user_id
    if user_id != token_user_id:
        raise HTTPException(
            status_code=403,
            detail="You cannot create tasks for another user"
        )

    # Task Manager Agent: Delegate task creation
    result = await TaskManagerAgent.create(user_id, task)

    # Log both subagent usages
    logger.info(
        f"[Subagent]: auth-agent.md | Operation: verify_jwt | User: {token_user_id}"
    )
    logger.info(
        f"[Subagent]: task-manager-agent.md | Operation: create | Task: {result['task_id']}"
    )

    return result
```

---

## MCP Tools Integration

**File**: `mcp-server/tools/auth_verify.py`

```python
# [Task]: T-018
# [From]: specs/phase-ii-web-app/spec.md §3.2
# [Subagent]: agents/auth-agent.md
# [MCP Tool]: verify_user_ownership
# [Author]: Asma Yaseen

from mcp import mcp_tool
from agents.auth_agent import AuthAgent

@mcp_tool
def verify_user_ownership(
    user_id: str,
    resource_id: int,
    resource_type: str = "task"
) -> dict:
    """
    MCP tool for user ownership verification.
    Used by OpenAI Agents SDK in Phase III.
    """
    try:
        is_owner = AuthAgent.verify_ownership(
            user_id=user_id,
            resource_id=resource_id,
            resource_type=resource_type
        )

        return {
            "status": "success",
            "is_owner": is_owner,
            "user_id": user_id,
            "resource_id": resource_id
        }

    except HTTPException as e:
        return {
            "status": "error",
            "error": e.detail,
            "status_code": e.status_code
        }
```

**Example MCP Call**:
```bash
curl -X POST http://localhost:8001/mcp/verify_user_ownership \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "auth_user_123",
    "resource_id": 5,
    "resource_type": "task"
  }'
```

---

## Frontend Integration

### File: `frontend/lib/api.ts`

```typescript
// [Task]: T-020
// [From]: specs/phase-ii-web-app/spec.md §4.1
// [Subagent]: agents/auth-agent.md (JWT token usage)
// [Author]: Asma Yaseen

export class ApiClient {
  private baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

  private async getAuthHeaders(): Promise<Headers> {
    // Get JWT token from Better Auth session
    const session = await auth.getSession();
    const token = session?.accessToken;

    if (!token) {
      throw new Error('Not authenticated');
    }

    return new Headers({
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,  // Auth Agent expects this format
    });
  }

  async getTasks(userId: string, status: string = 'all') {
    const headers = await this.getAuthHeaders();

    const response = await fetch(
      `${this.baseUrl}/api/${userId}/tasks?status=${status}`,
      { headers }
    );

    if (response.status === 401) {
      throw new Error('Token expired or invalid');
    }

    if (response.status === 403) {
      throw new Error('You cannot access another user\'s tasks');
    }

    return response.json();
  }

  // ... (similar for createTask, updateTask, deleteTask, completeTask)
}

export const api = new ApiClient();
```

---

## Security Requirements

### Environment Variables
```bash
# .env (backend)
BETTER_AUTH_SECRET=your-secret-key-min-32-chars
DATABASE_URL=postgresql://user:pass@neon.tech/dbname
```

```bash
# .env.local (frontend)
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-secret-key-min-32-chars  # MUST match backend
```

**Critical**: Both frontend and backend MUST use the SAME `BETTER_AUTH_SECRET`

### Token Format
Better Auth JWT payload:
```json
{
  "user_id": "auth_user_123",
  "email": "user@example.com",
  "name": "User Name",
  "iat": 1703409600,  // Issued at
  "exp": 1704014400   // Expires (7 days later)
}
```

### Error Responses
```python
# 401 Unauthorized - Missing or invalid token
{
  "detail": "Token expired"
}

# 403 Forbidden - Valid token, but user doesn't own resource
{
  "detail": "You cannot access another user's tasks"
}
```

---

## Testing

### Unit Tests (Phase II - Optional)
```python
# tests/unit/test_auth_agent.py
def test_verify_jwt_success():
    token = create_test_token(user_id="test_user")
    user_id = verify_jwt(f"Bearer {token}")
    assert user_id == "test_user"

def test_verify_jwt_expired():
    expired_token = create_test_token(exp=datetime.utcnow() - timedelta(days=1))
    with pytest.raises(HTTPException) as exc:
        verify_jwt(f"Bearer {expired_token}")
    assert exc.value.status_code == 401

def test_match_user_id_mismatch():
    with pytest.raises(HTTPException) as exc:
        match_user_id("user_a", "user_b")
    assert exc.value.status_code == 403
```

### Integration Tests (Phase II)
```python
# tests/integration/test_auth_workflow.py
async def test_user_isolation():
    # User A logs in
    token_a = await login("usera@test.com")

    # User A creates task
    response = await client.post(
        "/api/usera/tasks",
        headers={"Authorization": f"Bearer {token_a}"},
        json={"title": "User A's task"}
    )
    assert response.status_code == 200
    task_id = response.json()["task_id"]

    # User B logs in
    token_b = await login("userb@test.com")

    # User B tries to access User A's task
    response = await client.get(
        f"/api/usera/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token_b}"}
    )

    # Should be forbidden (403)
    assert response.status_code == 403
    assert "cannot access another user's" in response.json()["detail"]
```

---

## Performance Considerations

### JWT Decoding
- JWT verification is CPU-intensive (HMAC-SHA256)
- Consider caching decoded tokens for a short period (30 seconds)
- Use FastAPI dependency injection caching

### Database Queries
- User ownership checks require database queries
- Optimize with proper indexes on `user_id` columns
- Consider caching user permissions

---

## Logging Requirements

Every auth operation MUST log:
```python
logger.info(
    f"[Subagent]: auth-agent.md | "
    f"Operation: verify_jwt | "
    f"User: {user_id} | "
    f"Status: success"
)

logger.warning(
    f"[Subagent]: auth-agent.md | "
    f"Operation: verify_jwt | "
    f"Token: {token[:20]}... | "
    f"Error: {error_message}"
)
```

This enables judges to verify auth enforcement in Phase II submission.

---

## Future Extensions (Phase III+)

### Phase III: Chatbot Authentication
- MCP server uses `verify_user_ownership()` before task operations
- OpenAI Agents SDK includes `user_id` in all tool calls

### Phase V: Rate Limiting
- Track auth attempts per user
- Block repeated failed login attempts
- Publish auth events to Kafka

---

## Compliance Checklist

Before using this subagent, verify:
- [ ] Constitution principles followed (`.specify/memory/constitution.md`)
- [ ] `BETTER_AUTH_SECRET` set in both frontend and backend
- [ ] JWT verification applied to ALL authenticated routes
- [ ] User ID matching enforced in all routes
- [ ] Subagent usage logged in code
- [ ] Task ID referenced in code comments
- [ ] Spec section referenced in code comments

---

## Related Files

- **Specification**: `specs/phase-ii-web-app/spec.md`
- **Plan**: `specs/phase-ii-web-app/plan.md`
- **Tasks**: `specs/phase-ii-web-app/tasks.md`
- **Backend Middleware**: `backend/middleware/jwt.py`
- **Backend Routes**: `backend/routes/tasks.py`, `backend/routes/auth.py`
- **Frontend API Client**: `frontend/lib/api.ts`
- **MCP Tools**: `mcp-server/tools/auth_verify.py`
- **Task Manager Subagent**: `agents/task-manager-agent.md`

---

**Bonus Points**: This subagent contributes to the +200 Reusable Intelligence bonus for Phase II.

**Judges will verify**:
- JWT middleware implemented in all authenticated routes
- User isolation working (User A cannot access User B's resources)
- Logging shows "Using auth-agent.md"
- MCP tool `verify_user_ownership` available
- Frontend includes JWT token in all API requests
