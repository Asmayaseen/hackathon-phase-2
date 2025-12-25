# [Task]: T080
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II - BONUS
# [Subagent]: agents/task-manager-agent.md

"""
Task CRUD Operations MCP Tool

Implements task_crud_operation for AI agents to interact with the Todo App backend.
Provides create, read, update, delete, and complete operations with user isolation.
"""

import httpx
import logging
import os
from typing import Any

logger = logging.getLogger(__name__)

# Backend API configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
REQUEST_TIMEOUT = 10.0  # seconds


async def task_crud_operation(
    user_id: int,
    operation: str,
    task_data: dict[str, Any]
) -> dict[str, Any]:
    """
    Execute task CRUD operation via backend API.

    [Subagent]: agents/task-manager-agent.md

    Args:
        user_id: User ID from verified JWT token
        operation: "create" | "list" | "get" | "update" | "delete" | "complete"
        task_data: Operation-specific parameters

    Returns:
        dict: {
            "success": bool,
            "data": dict | list | None,
            "message": str
        }

    Operations:
        create: task_data = {"title": str, "description": str | None}
        list: task_data = {"completed": bool | None}
        get: task_data = {"task_id": int}
        update: task_data = {"task_id": int, "title": str | None, "description": str | None}
        delete: task_data = {"task_id": int}
        complete: task_data = {"task_id": int}
    """
    logger.info(f"[MCP Tool] task_crud_operation: user_id={user_id}, operation={operation}")

    # Validate operation type
    valid_operations = ["create", "list", "get", "update", "delete", "complete"]
    if operation not in valid_operations:
        return {
            "success": False,
            "data": None,
            "message": f"Invalid operation '{operation}'. Must be one of: {valid_operations}"
        }

    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            # CREATE: POST /api/{user_id}/tasks
            if operation == "create":
                title = task_data.get("title")
                description = task_data.get("description")

                if not title:
                    return {
                        "success": False,
                        "data": None,
                        "message": "Title is required for create operation"
                    }

                response = await client.post(
                    f"{BACKEND_URL}/api/{user_id}/tasks",
                    json={"title": title, "description": description}
                )
                response.raise_for_status()

                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Task created successfully"
                }

            # LIST: GET /api/{user_id}/tasks
            elif operation == "list":
                params = {}
                if "completed" in task_data:
                    params["completed"] = task_data["completed"]

                response = await client.get(
                    f"{BACKEND_URL}/api/{user_id}/tasks",
                    params=params
                )
                response.raise_for_status()
                tasks = response.json()

                return {
                    "success": True,
                    "data": tasks,
                    "message": f"Retrieved {len(tasks)} tasks"
                }

            # GET: GET /api/{user_id}/tasks/{task_id}
            elif operation == "get":
                task_id = task_data.get("task_id")

                if not task_id:
                    return {
                        "success": False,
                        "data": None,
                        "message": "task_id is required for get operation"
                    }

                response = await client.get(
                    f"{BACKEND_URL}/api/{user_id}/tasks/{task_id}"
                )
                response.raise_for_status()

                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Task retrieved successfully"
                }

            # UPDATE: PUT /api/{user_id}/tasks/{task_id}
            elif operation == "update":
                task_id = task_data.get("task_id")
                title = task_data.get("title")
                description = task_data.get("description")

                if not task_id:
                    return {
                        "success": False,
                        "data": None,
                        "message": "task_id is required for update operation"
                    }

                update_payload = {}
                if title is not None:
                    update_payload["title"] = title
                if description is not None:
                    update_payload["description"] = description

                response = await client.put(
                    f"{BACKEND_URL}/api/{user_id}/tasks/{task_id}",
                    json=update_payload
                )
                response.raise_for_status()

                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Task updated successfully"
                }

            # DELETE: DELETE /api/{user_id}/tasks/{task_id}
            elif operation == "delete":
                task_id = task_data.get("task_id")

                if not task_id:
                    return {
                        "success": False,
                        "data": None,
                        "message": "task_id is required for delete operation"
                    }

                response = await client.delete(
                    f"{BACKEND_URL}/api/{user_id}/tasks/{task_id}"
                )
                response.raise_for_status()

                return {
                    "success": True,
                    "data": None,
                    "message": "Task deleted successfully"
                }

            # COMPLETE: PATCH /api/{user_id}/tasks/{task_id}/complete
            elif operation == "complete":
                task_id = task_data.get("task_id")

                if not task_id:
                    return {
                        "success": False,
                        "data": None,
                        "message": "task_id is required for complete operation"
                    }

                response = await client.patch(
                    f"{BACKEND_URL}/api/{user_id}/tasks/{task_id}/complete"
                )
                response.raise_for_status()

                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Task completion toggled successfully"
                }

    except httpx.HTTPStatusError as e:
        logger.error(f"[MCP Tool] HTTP error: {e.response.status_code} - {e.response.text}")

        # Parse backend error response
        error_detail = "Operation failed"
        try:
            error_json = e.response.json()
            error_detail = error_json.get("detail", error_detail)
        except Exception:
            error_detail = e.response.text

        return {
            "success": False,
            "data": None,
            "message": f"Backend error ({e.response.status_code}): {error_detail}"
        }

    except httpx.RequestError as e:
        logger.error(f"[MCP Tool] Request error: {str(e)}")
        return {
            "success": False,
            "data": None,
            "message": f"Connection error: {str(e)}"
        }

    except Exception as e:
        logger.error(f"[MCP Tool] Unexpected error: {str(e)}")
        return {
            "success": False,
            "data": None,
            "message": f"Unexpected error: {str(e)}"
        }
