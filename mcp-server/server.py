# [Task]: T079, T082, T083
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II - BONUS

"""
MCP Server for Phase II Todo App

Provides AI agent tools for task management and authentication.
Implements official MCP SDK on port 8001.

Tools:
- task_crud_operation: Execute task CRUD operations with user isolation
- verify_user_ownership: Validate user ownership of resources
"""

import logging
from typing import Any
from mcp.server.fastmcp import FastMCP
from tools.task_crud import task_crud_operation
from tools.auth_verify import verify_user_ownership_tool

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize MCP server
mcp = FastMCP("Phase II Todo MCP Server")

@mcp.tool()
async def task_crud_operation_tool(
    user_id: int,
    operation: str,
    task_data: dict[str, Any]
) -> dict[str, Any]:
    """
    Execute task CRUD operations with user isolation.

    [Subagent]: agents/task-manager-agent.md

    Args:
        user_id: User ID from verified JWT token
        operation: One of "create", "list", "get", "update", "delete", "complete"
        task_data: Operation-specific data (title, description, task_id, filters, etc.)

    Returns:
        dict: {
            "success": bool,
            "data": dict | list | None,
            "message": str
        }

    Examples:
        Create task:
        {
            "user_id": 123,
            "operation": "create",
            "task_data": {"title": "Buy groceries", "description": "Milk, eggs, bread"}
        }

        List tasks:
        {
            "user_id": 123,
            "operation": "list",
            "task_data": {"completed": false}
        }

        Toggle complete:
        {
            "user_id": 123,
            "operation": "complete",
            "task_data": {"task_id": 456}
        }
    """
    logger.info(f"MCP Tool: task_crud_operation - user_id={user_id}, operation={operation}")

    try:
        result = await task_crud_operation(user_id, operation, task_data)
        logger.info(f"MCP Tool: task_crud_operation - success for user {user_id}")
        return result

    except Exception as e:
        logger.error(f"MCP Tool: task_crud_operation - error: {str(e)}")
        return {
            "success": False,
            "data": None,
            "message": f"Operation failed: {str(e)}"
        }


@mcp.tool()
async def verify_user_ownership(
    token: str,
    resource_user_id: int
) -> dict[str, Any]:
    """
    Verify user ownership of a resource using JWT token.

    [Subagent]: agents/auth-agent.md

    Args:
        token: JWT token from Authorization header
        resource_user_id: User ID associated with the resource being accessed

    Returns:
        dict: {
            "authorized": bool,
            "user_id": int | None,
            "message": str
        }

    Examples:
        Authorized access:
        {
            "token": "eyJhbGc...",
            "resource_user_id": 123
        }
        → {"authorized": true, "user_id": 123, "message": "User ownership verified"}

        Unauthorized access:
        {
            "token": "eyJhbGc...",
            "resource_user_id": 456
        }
        → {"authorized": false, "user_id": 123, "message": "User does not own this resource"}
    """
    logger.info(f"MCP Tool: verify_user_ownership - resource_user_id={resource_user_id}")

    try:
        result = await verify_user_ownership_tool(token, resource_user_id)
        logger.info(f"MCP Tool: verify_user_ownership - authorized={result['authorized']}")
        return result

    except Exception as e:
        logger.error(f"MCP Tool: verify_user_ownership - error: {str(e)}")
        return {
            "authorized": False,
            "user_id": None,
            "message": f"Verification failed: {str(e)}"
        }


@mcp.tool()
async def health_check() -> dict[str, str]:
    """
    Health check endpoint for MCP server monitoring.

    Returns:
        dict: Server status and version
    """
    return {
        "status": "healthy",
        "service": "Phase II Todo MCP Server",
        "version": "1.0.0",
        "tools": ["task_crud_operation", "verify_user_ownership", "health_check"]
    }


if __name__ == "__main__":
    # Run MCP server on port 8001
    logger.info("Starting Phase II Todo MCP Server on port 8001...")
    logger.info("Registered tools: task_crud_operation, verify_user_ownership, health_check")

    # Note: FastMCP handles the server startup internally
    # The actual server will be started via: python -m mcp.server.fastmcp server:mcp
    mcp.run()
