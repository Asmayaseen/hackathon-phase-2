# Task Manager Subagent

**Version**: 1.0.0
**Created**: 2025-12-25
**Author**: Asma Yaseen
**Type**: Reusable Intelligence (Subagent)
**Bonus Points**: +200 (Reusable Intelligence)

---

## Purpose

Handles ALL Task CRUD (Create, Read, Update, Delete) operations with **automatic user isolation** and **JWT-based security**. This subagent encapsulates task management logic to ensure consistent behavior across all features.

---

## When to Use

Use this subagent when implementing ANY task-related operation:

- ✅ **specs/phase-ii-web-app/spec.md** - Task CRUD features
- ✅ **backend/routes/tasks.py** - API endpoints for tasks
- ✅ **mcp-server/tools/task_crud.py** - MCP tools for AI agents
- ✅ **specs/phase-iii-chatbot/spec.md** - Natural language task management (future)

**Trigger Conditions**:
- User needs to create, read, update, delete, or complete a task
- API endpoint receives task-related request
- AI agent (ChatGPT, OpenAI Agents SDK) needs to manipulate tasks via MCP
- Any operation involving the `tasks` table in the database

---

## Capabilities

### 1. Create Task
**Operation**: `create_task(user_id, task_data)`

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "title": "Buy groceries",
    "description": "Milk, eggs, bread"  # Optional
}
```

**Output**:
```python
{
    "task_id": 5,
    "status": "created",
    "title": "Buy groceries",
    "user_id": "auth_user_123",
    "completed": false,
    "created_at": "2025-12-25T10:30:00Z"
}
```

**User Isolation**: Task automatically associated with `user_id` from JWT

**Database Operation**:
```python
# SQLModel
task = Task(
    user_id=user_id,  # From JWT
    title=task_data.title,
    description=task_data.description,
    completed=False
)
session.add(task)
session.commit()
```

---

### 2. List Tasks
**Operation**: `list_tasks(user_id, status="all")`

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "status": "pending" | "completed" | "all"
}
```

**Output**:
```python
[
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completed": false,
        "created_at": "2025-12-25T10:30:00Z",
        "updated_at": "2025-12-25T10:30:00Z"
    },
    ...
]
```

**User Isolation**: Query filtered by `user_id` - user ONLY sees their own tasks

**Database Operation**:
```python
# SQLModel
query = select(Task).where(Task.user_id == user_id)
if status == "pending":
    query = query.where(Task.completed == False)
elif status == "completed":
    query = query.where(Task.completed == True)
tasks = session.exec(query).all()
```

---

### 3. Update Task
**Operation**: `update_task(user_id, task_id, updates)`

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "task_id": 5,
    "updates": {
        "title": "Buy groceries and fruits",  # Optional
        "description": "Updated description"  # Optional
    }
}
```

**Output**:
```python
{
    "task_id": 5,
    "status": "updated",
    "title": "Buy groceries and fruits",
    "description": "Updated description"
}
```

**User Isolation**: Verify user owns task before update

**Database Operation**:
```python
# SQLModel
task = session.exec(
    select(Task).where(Task.id == task_id, Task.user_id == user_id)
).first()
if not task:
    raise HTTPException(status_code=404, detail="Task not found")
if updates.get("title"):
    task.title = updates["title"]
if updates.get("description"):
    task.description = updates["description"]
task.updated_at = datetime.utcnow()
session.commit()
```

---

### 4. Complete Task
**Operation**: `complete_task(user_id, task_id)`

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "task_id": 3
}
```

**Output**:
```python
{
    "task_id": 3,
    "status": "completed",
    "title": "Call mom",
    "completed": true
}
```

**User Isolation**: Verify user owns task before marking complete

**Database Operation**:
```python
# SQLModel
task = session.exec(
    select(Task).where(Task.id == task_id, Task.user_id == user_id)
).first()
if not task:
    raise HTTPException(status_code=404, detail="Task not found")
task.completed = True
task.updated_at = datetime.utcnow()
session.commit()
```

---

### 5. Delete Task
**Operation**: `delete_task(user_id, task_id)`

**Input**:
```python
{
    "user_id": "auth_user_123",  # From JWT token
    "task_id": 2
}
```

**Output**:
```python
{
    "task_id": 2,
    "status": "deleted",
    "title": "Old task"
}
```

**User Isolation**: Verify user owns task before deletion

**Database Operation**:
```python
# SQLModel
task = session.exec(
    select(Task).where(Task.id == task_id, Task.user_id == user_id)
).first()
if not task:
    raise HTTPException(status_code=404, detail="Task not found")
session.delete(task)
session.commit()
```

---

## MCP Tools Integration

This subagent exposes operations via MCP tools for AI agents:

**MCP Server Location**: `mcp-server/tools/task_crud.py`

**Available MCP Tools**:
```python
@mcp_tool
def task_crud_operation(
    user_id: str,
    operation: str,  # "create" | "list" | "update" | "complete" | "delete"
    task_data: dict
) -> dict:
    """
    Universal task CRUD operation via MCP.
    Used by OpenAI Agents SDK in Phase III.
    """
    # Delegates to TaskManagerAgent methods
    pass
```

**Example MCP Call**:
```bash
curl -X POST http://localhost:8001/mcp/task_crud_operation \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "auth_user_123",
    "operation": "create",
    "task_data": {
      "title": "Buy groceries",
      "description": "Milk, eggs, bread"
    }
  }'
```

---

## Backend Integration

### File: `backend/routes/tasks.py`

```python
# [Task]: T-015
# [From]: specs/phase-ii-web-app/spec.md §2.1
# [Subagent]: agents/task-manager-agent.md
# [Author]: Asma Yaseen

from fastapi import APIRouter, Depends, HTTPException
from agents.task_manager import TaskManagerAgent
from middleware.jwt import verify_jwt

router = APIRouter()

@router.post("/api/{user_id}/tasks")
async def create_task(
    user_id: str,
    task: TaskCreate,
    token_user_id: str = Depends(verify_jwt)
):
    # Verify user_id matches JWT
    if user_id != token_user_id:
        raise HTTPException(status_code=403, detail="Forbidden")

    # Delegate to subagent
    result = await TaskManagerAgent.create(user_id, task)

    # Log subagent usage
    logger.info(f"[Subagent]: task-manager-agent.md | Operation: create | Task: {result['task_id']}")

    return result

@router.get("/api/{user_id}/tasks")
async def list_tasks(
    user_id: str,
    status: str = "all",
    token_user_id: str = Depends(verify_jwt)
):
    if user_id != token_user_id:
        raise HTTPException(status_code=403, detail="Forbidden")

    result = await TaskManagerAgent.list(user_id, status)
    logger.info(f"[Subagent]: task-manager-agent.md | Operation: list | Count: {len(result)}")

    return result

# ... (similar for update, complete, delete)
```

---

## Security Requirements

### JWT User Isolation
- **ALWAYS** verify `user_id` from JWT token matches request `user_id`
- **NEVER** trust `user_id` from request body or URL without JWT verification
- **ALL** database queries MUST filter by `user_id`

### SQL Injection Prevention
- Use SQLModel parameterized queries ONLY
- NEVER concatenate SQL strings with user input

### Error Handling
```python
# Good
if not task:
    raise HTTPException(status_code=404, detail="Task not found")

# Bad
if not task:
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found for user {user_id}")
    # ❌ Exposes internal IDs and user info
```

---

## Performance Considerations

### Database Connection Pooling
- Use SQLModel session with connection pooling
- Configure `max_overflow` and `pool_size` in `backend/db.py`

### Query Optimization
- Index `user_id` column in `tasks` table
- Index `completed` column for status filtering
- Fetch only required fields (avoid `SELECT *`)

### Benchmarks
- Task CRUD operations: <100ms p95
- List operations: <200ms p95 for 100 tasks

---

## Testing

### Unit Tests (Phase II - Optional)
```python
# tests/unit/test_task_manager_agent.py
def test_create_task():
    result = TaskManagerAgent.create(
        user_id="test_user",
        task_data={"title": "Test task"}
    )
    assert result["status"] == "created"
    assert result["user_id"] == "test_user"

def test_user_isolation():
    # User A creates task
    task_a = TaskManagerAgent.create("user_a", {"title": "Task A"})

    # User B tries to list tasks
    tasks_b = TaskManagerAgent.list("user_b")

    # User B should NOT see User A's task
    assert task_a["task_id"] not in [t["id"] for t in tasks_b]
```

### Integration Tests (Phase II)
```python
# tests/integration/test_task_api.py
async def test_task_crud_workflow():
    # Login as User A
    token_a = await login("user_a@test.com")

    # Create task
    response = await client.post(
        "/api/user_a/tasks",
        headers={"Authorization": f"Bearer {token_a}"},
        json={"title": "Test task"}
    )
    assert response.status_code == 200
    task_id = response.json()["task_id"]

    # List tasks
    response = await client.get(
        "/api/user_a/tasks",
        headers={"Authorization": f"Bearer {token_a}"}
    )
    assert len(response.json()) == 1

    # Verify User B cannot access User A's task
    token_b = await login("user_b@test.com")
    response = await client.get(
        f"/api/user_a/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token_b}"}
    )
    assert response.status_code == 403  # Forbidden
```

---

## Logging Requirements

Every subagent operation MUST log:
```python
logger.info(
    f"[Subagent]: task-manager-agent.md | "
    f"Operation: {operation} | "
    f"User: {user_id} | "
    f"TaskID: {task_id} | "
    f"Status: {status}"
)
```

This enables judges to verify subagent usage in Phase II submission.

---

## Future Extensions (Phase III+)

### Phase III: Natural Language Integration
- OpenAI Agents SDK calls `task_crud_operation()` MCP tool
- User: "Add a task to buy groceries"
- Agent: Calls MCP tool with operation="create"

### Phase V: Event-Driven Architecture
- Task operations publish to Kafka `task-events` topic
- Recurring tasks, notifications consume events

---

## Compliance Checklist

Before using this subagent, verify:
- [ ] Constitution principles followed (`.specify/memory/constitution.md`)
- [ ] JWT verification middleware implemented
- [ ] User isolation enforced in ALL queries
- [ ] SQLModel parameterized queries used
- [ ] Subagent usage logged in code
- [ ] Task ID referenced in code comments
- [ ] Spec section referenced in code comments

---

## Related Files

- **Specification**: `specs/phase-ii-web-app/spec.md`
- **Plan**: `specs/phase-ii-web-app/plan.md`
- **Tasks**: `specs/phase-ii-web-app/tasks.md`
- **Backend Routes**: `backend/routes/tasks.py`
- **MCP Tools**: `mcp-server/tools/task_crud.py`
- **Auth Subagent**: `agents/auth-agent.md`
- **Database Models**: `backend/models.py`

---

**Bonus Points**: This subagent contributes to the +200 Reusable Intelligence bonus for Phase II.

**Judges will verify**:
- Subagent integrated in backend routes
- Logging shows "Using task-manager-agent.md"
- MCP tools available at `localhost:8001/mcp/task_crud_operation`
- User isolation working (User A cannot see User B's tasks)
