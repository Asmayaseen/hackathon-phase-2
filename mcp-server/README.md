# MCP Server - Phase II Todo App

**[Task]**: T085
**[Spec]**: specs/001-phase-ii-web-app/spec.md
**[Phase]**: Hackathon II Phase II - BONUS

## Overview

MCP (Model Context Protocol) server providing AI agent tools for the Phase II Todo App. Implements the official MCP SDK to expose task management and authentication operations as standardized AI tools.

**Port**: 8001
**Protocol**: MCP (Model Context Protocol)
**Tools**: 3

## Available Tools

### 1. task_crud_operation

Execute task CRUD operations with user isolation.

**Subagent**: [agents/task-manager-agent.md](../agents/task-manager-agent.md)

**Parameters**:
- `user_id` (int): User ID from verified JWT token
- `operation` (str): One of "create", "list", "get", "update", "delete", "complete"
- `task_data` (dict): Operation-specific parameters

**Operations**:

```python
# CREATE
{
    "user_id": 123,
    "operation": "create",
    "task_data": {
        "title": "Buy groceries",
        "description": "Milk, eggs, bread"
    }
}

# LIST
{
    "user_id": 123,
    "operation": "list",
    "task_data": {
        "completed": false  # Optional filter
    }
}

# GET
{
    "user_id": 123,
    "operation": "get",
    "task_data": {
        "task_id": 456
    }
}

# UPDATE
{
    "user_id": 123,
    "operation": "update",
    "task_data": {
        "task_id": 456,
        "title": "Buy organic groceries",
        "description": "Updated description"
    }
}

# DELETE
{
    "user_id": 123,
    "operation": "delete",
    "task_data": {
        "task_id": 456
    }
}

# TOGGLE COMPLETE
{
    "user_id": 123,
    "operation": "complete",
    "task_data": {
        "task_id": 456
    }
}
```

**Response Format**:
```json
{
    "success": true,
    "data": { ... },
    "message": "Operation successful"
}
```

### 2. verify_user_ownership

Verify user ownership of a resource using JWT token.

**Subagent**: [agents/auth-agent.md](../agents/auth-agent.md)

**Parameters**:
- `token` (str): JWT token from Authorization header (without "Bearer " prefix)
- `resource_user_id` (int): User ID associated with the resource

**Example**:
```python
{
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "resource_user_id": 123
}
```

**Response Format**:
```json
{
    "authorized": true,
    "user_id": 123,
    "message": "User ownership verified"
}
```

### 3. health_check

Health check endpoint for monitoring.

**Response**:
```json
{
    "status": "healthy",
    "service": "Phase II Todo MCP Server",
    "version": "1.0.0",
    "tools": ["task_crud_operation", "verify_user_ownership", "health_check"]
}
```

## Setup

### Prerequisites

- Python 3.11+
- Backend API running on http://localhost:8000
- `BETTER_AUTH_SECRET` environment variable (must match backend)

### Installation

```bash
cd mcp-server
pip install -r requirements.txt
```

### Environment Variables

Create `.env` file:

```env
# Backend API URL
BACKEND_URL=http://localhost:8000

# JWT Secret (MUST match backend)
BETTER_AUTH_SECRET=your-secret-key-here
```

### Run Server

```bash
# Development mode
python -m mcp.server.fastmcp server:mcp

# Or with uvicorn
uvicorn server:mcp --host 0.0.0.0 --port 8001 --reload
```

## Testing

### Manual Testing with curl

```bash
# Health check
curl http://localhost:8001/health

# Task CRUD operation (example - actual MCP protocol differs)
curl -X POST http://localhost:8001/mcp/task_crud_operation \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 123,
    "operation": "list",
    "task_data": {"completed": false}
  }'

# Verify user ownership
curl -X POST http://localhost:8001/mcp/verify_user_ownership \
  -H "Content-Type: application/json" \
  -d '{
    "token": "eyJhbGc...",
    "resource_user_id": 123
  }'
```

### Integration with AI Agents

**Claude Code**:
```python
# Agent will automatically discover and use MCP tools
# when MCP server is running on port 8001
```

**OpenAI Agents SDK** (Phase III):
```python
from openai import OpenAI

client = OpenAI()

# MCP tools will be available as function calls
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "List my tasks"}],
    tools=[
        {
            "type": "function",
            "function": {
                "name": "task_crud_operation",
                "description": "Execute task CRUD operations",
                "parameters": { ... }
            }
        }
    ]
)
```

## Project Structure

```
mcp-server/
├── server.py              # MCP server initialization and tool registration
├── tools/
│   ├── __init__.py        # Tool exports
│   ├── task_crud.py       # Task CRUD operations implementation
│   └── auth_verify.py     # JWT verification implementation
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Architecture

```
┌─────────────────┐
│   AI Agent      │
│  (Claude Code)  │
└────────┬────────┘
         │ MCP Protocol
         │ (port 8001)
         ▼
┌─────────────────┐
│   MCP Server    │
│  - task_crud    │
│  - auth_verify  │
└────────┬────────┘
         │ HTTP/REST
         │ (port 8000)
         ▼
┌─────────────────┐
│  FastAPI Backend│
│  - Task routes  │
│  - Auth routes  │
└────────┬────────┘
         │ SQL
         ▼
┌─────────────────┐
│  Neon Postgres  │
│  - users table  │
│  - tasks table  │
└─────────────────┘
```

## Security

### User Isolation

All task operations enforce user isolation:
- `user_id` must be extracted from verified JWT token
- Backend routes verify ownership before queries
- Database queries filter by `user_id` from token (not from path/body)

### JWT Verification

- Token signature verified with `BETTER_AUTH_SECRET`
- Token expiration checked (24-hour TTL)
- User ID extracted from "sub" claim
- Ownership verified before resource access

### Error Handling

MCP tools return structured error responses:
- 401: Invalid/expired token → "Token has expired"
- 403: Ownership mismatch → "User does not own this resource"
- 404: Resource not found → "Task not found"
- 500: Server error → "Backend API unavailable"

## Logging

All operations are logged with context:

```
2025-12-25 08:00:00 - INFO - [MCP Tool] task_crud_operation: user_id=123, operation=list
2025-12-25 08:00:01 - INFO - [MCP Tool] task_crud_operation: success for user 123
2025-12-25 08:00:02 - INFO - [MCP Tool] verify_user_ownership: resource_user_id=123
2025-12-25 08:00:02 - INFO - [MCP Tool] User ownership verified for user_id=123
```

## Troubleshooting

### MCP Server Won't Start

**Error**: "BETTER_AUTH_SECRET not configured"
**Fix**: Add `BETTER_AUTH_SECRET=...` to `.env` file

**Error**: "Connection refused to backend"
**Fix**: Ensure FastAPI backend is running on port 8000

### Tools Not Working

**Error**: "Backend error (401): Invalid token"
**Fix**: Ensure MCP server and backend use same `BETTER_AUTH_SECRET`

**Error**: "Backend error (403): User does not own resource"
**Fix**: Verify `user_id` matches token user_id

## Bonus Points Criteria

✅ **Official MCP SDK**: Uses `mcp` and `fastmcp` packages
✅ **Port 8001**: Server runs on required port
✅ **3+ Tools**: Implements 3 tools (task_crud, auth_verify, health_check)
✅ **Subagent Integration**: References task-manager-agent.md and auth-agent.md
✅ **Error Handling**: Comprehensive error responses with logging
✅ **Documentation**: Complete README with examples

## Related Documentation

- [Task Manager Subagent](../agents/task-manager-agent.md)
- [Auth Subagent](../agents/auth-agent.md)
- [Backend API](../backend/README.md)
- [Project Specification](../specs/001-phase-ii-web-app/spec.md)

## Version

**Version**: 1.0.0
**Created**: 2025-12-25
**Author**: Asma Yaseen
**Project**: Evolution of Todo - Hackathon Phase II
