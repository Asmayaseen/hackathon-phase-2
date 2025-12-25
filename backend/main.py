# [Task]: T011
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from db import init_db
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup/shutdown events.

    Initializes database tables on startup.
    """
    # Startup: Create database tables
    await init_db()
    print("✅ Database tables created successfully")
    yield
    # Shutdown: Cleanup (if needed)
    print("🔴 Shutting down application")


# Create FastAPI app
app = FastAPI(
    title="Phase II Todo App API",
    description="Full-stack todo application with JWT authentication and user isolation",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Next.js development server
        "http://127.0.0.1:3000",
        os.getenv("FRONTEND_URL", "http://localhost:3000"),
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring and deployment.

    Returns:
        dict: Status message indicating API is healthy
    """
    return {
        "status": "healthy",
        "service": "Phase II Todo App API",
        "version": "1.0.0"
    }


@app.get("/")
async def root():
    """
    Root endpoint with API information.

    Returns:
        dict: Welcome message and documentation link
    """
    return {
        "message": "Phase II Todo App API",
        "docs": "/docs",
        "health": "/health"
    }


# Mount auth routes (T025)
from routes.auth import router as auth_router
app.include_router(auth_router)

# Mount task routes (T039)
from routes.tasks import router as tasks_router
app.include_router(tasks_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
