# Task Manager Subagent Specification

**[Task]**: T076
**[Spec]**: specs/001-phase-ii-web-app/spec.md
**[Phase]**: Hackathon II Phase II - BONUS

## Purpose

Reusable intelligence specification for task CRUD operations with user isolation. This subagent provides patterns, usage examples, and integration guidelines for AI agents and developers implementing task management features.

## When to Use

Use this subagent when:
- Implementing task CRUD operations (create, read, update, delete, complete)
- Ensuring user isolation on task queries
- Integrating task management with MCP tools
- Implementing task list views with filtering

## Parameters

### Task CRUD Operations

**Create Task**:
```python
user_id: int  # From JWT token
title: str    # Required, max 500 chars
description: str | None  # Optional, max 2000 chars
```

**Read/List Tasks**:
```python
user_id: int  # From JWT token
completed: bool | None  # Optional filter
```

**Update Task**:
```python
user_id: int  # From JWT token
task_id: int  # Task to update
title: str | None  # Optional new title
description: str | None  # Optional new description
```

**Delete Task**:
```python
user_id: int  # From JWT token
task_id: int  # Task to delete
```

**Toggle Complete**:
```python
user_id: int  # From JWT token
task_id: int  # Task to toggle
```

## Return Values

**Task Object**:
```json
{
  "id": 123,
  "user_id": 456,
  "title": "Complete hackathon",
  "description": "Build full-stack todo app",
  "completed": false,
  "created_at": "2025-12-25T10:30:00Z",
  "updated_at": "2025-12-25T10:30:00Z"
}
```

**Task List**:
```json
[
  {...task1...},
  {...task2...},
  {...task3...}
]
```

## Error Handling

### Common Errors

**401 Unauthorized**:
- Missing or invalid JWT token
- Token expired
- **Resolution**: Redirect to login, prompt re-authentication

**403 Forbidden**:
- User trying to access another user's task
- user_id from JWT doesn't match path parameter
- **Resolution**: Return error, enforce user isolation

**404 Not Found**:
- Task ID doesn't exist
- Task was deleted
- **Resolution**: Remove from UI, show error message

**400 Bad Request**:
- Title empty or > 500 chars
- Description > 2000 chars
- **Resolution**: Show validation error to user

## Integration Examples

### Backend Route Example (FastAPI)

```python
# [Subagent]: agents/task-manager-agent.md

@router.post("/api/{user_id}/tasks")
async def create_task(
    user_id: int,
    task_data: TaskCreate,
    current_user_id: int = Depends(get_current_user_id),
    session: AsyncSession = Depends(get_session)
):
    # Verify user owns this resource
    await verify_user_ownership(user_id, current_user_id)

    # Create task with user_id from JWT
    new_task = Task(
        user_id=current_user_id,
        title=task_data.title,
        description=task_data.description,
        completed=False
    )

    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)

    return new_task
```

### MCP Tool Example

```python
# [Subagent]: agents/task-manager-agent.md
# [MCP Tool]: task_crud_operation

async def task_crud_operation(user_id: int, operation: str, task_data: dict):
    """
    Execute task CRUD operation via MCP.

    Args:
        user_id: User ID from JWT
        operation: "create" | "read" | "update" | "delete" | "complete"
        task_data: Task details (title, description, task_id, etc.)

    Returns:
        dict: {"success": true, "task": {...}, "message": "..."}
    """
    if operation == "create":
        response = await backend_api_client.post(
            f"/api/{user_id}/tasks",
            json={"title": task_data["title"], "description": task_data.get("description")}
        )
        return {
            "success": True,
            "task": response.json(),
            "message": "Task created successfully"
        }

    elif operation == "list":
        params = {"completed": task_data.get("completed")}
        response = await backend_api_client.get(f"/api/{user_id}/tasks", params=params)
        return {
            "success": True,
            "tasks": response.json(),
            "message": f"Retrieved {len(response.json())} tasks"
        }

    # ... other operations
```

### Frontend Example (React/Next.js)

```typescript
// [Subagent]: agents/task-manager-agent.md

const createTask = async (title: string, description?: string) => {
  const userId = getUserId();
  try {
    const task = await tasksAPI.create(userId, title, description);
    setTasks((prev) => [task, ...prev]);  // Add to beginning
    return task;
  } catch (error) {
    if (error.response?.status === 403) {
      alert("You don't have permission to create tasks");
    }
    throw error;
  }
};
```

## Best Practices

1. **Always filter by user_id**: Every task query MUST include `WHERE user_id = ?`
2. **Use JWT for user_id**: Extract user_id from verified JWT token, never trust client input
3. **Verify ownership**: Before update/delete, verify task belongs to user
4. **Update timestamps**: Set `updated_at` on every modification
5. **Sort by created_at**: Default task list sorting is newest first
6. **Handle empty state**: Show helpful message when task list is empty
7. **Log subagent usage**: Include comment `# [Subagent]: agents/task-manager-agent.md` in code

## Security Considerations

- **User Isolation**: Never expose tasks from other users
- **SQL Injection**: Use parameterized queries (SQLModel handles this)
- **Input Validation**: Enforce max lengths (title: 500, description: 2000)
- **Authorization**: Verify user_id from JWT matches path parameter

## Performance Tips

- **Index user_id**: Database index on `tasks.user_id` for fast queries
- **Index completed**: Database index on `tasks.completed` for filtered queries
- **Limit results**: Consider pagination for users with 1000+ tasks
- **Async operations**: All database operations should be async/await

## Related Subagents

- **auth-agent.md**: JWT verification and user ownership validation
- **MCP server tools**: task_crud_operation, verify_user_ownership

## Version

Version: 1.0.0
Created: 2025-12-25
Author: Asma Yaseen
