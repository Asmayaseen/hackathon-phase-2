# [Task]: T020, T021, T022, T023, T024
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import Dict
import re
from datetime import datetime, timedelta

from db import get_session
from models import User
from schemas import UserCreate, UserLogin, AuthResponse, ErrorResponse
from utils.auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

# Rate limiting storage (in-memory for simplicity)
login_attempts: Dict[str, list] = {}
MAX_LOGIN_ATTEMPTS = 5
RATE_LIMIT_WINDOW = 60  # seconds


def check_rate_limit(ip_address: str) -> bool:
    """
    Implements FR-007: Rate limiting on login endpoint (max 5 attempts/minute/IP)

    Args:
        ip_address: Client IP address

    Returns:
        bool: True if under rate limit, False if exceeded
    """
    now = datetime.utcnow()
    cutoff = now - timedelta(seconds=RATE_LIMIT_WINDOW)

    if ip_address not in login_attempts:
        login_attempts[ip_address] = []

    # Remove old attempts outside the time window
    login_attempts[ip_address] = [
        attempt_time for attempt_time in login_attempts[ip_address]
        if attempt_time > cutoff
    ]

    # Check if limit exceeded
    if len(login_attempts[ip_address]) >= MAX_LOGIN_ATTEMPTS:
        return False

    # Add current attempt
    login_attempts[ip_address].append(now)
    return True


def validate_email(email: str) -> bool:
    """
    Implements FR-002: Email validation with regex

    Args:
        email: Email address to validate

    Returns:
        bool: True if valid email format
    """
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_regex, email) is not None


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    session: AsyncSession = Depends(get_session)
):
    """
    Register a new user account.

    Implements:
    - FR-001: User registration with email and password
    - FR-002: Email validation
    - FR-003: Password hashing with bcrypt
    - FR-004: JWT token generation

    Args:
        user_data: User registration data (email, password)
        session: Database session

    Returns:
        AuthResponse: JWT token and user info

    Raises:
        HTTPException: 400 if invalid email, 409 if email already exists
    """
    # Validate email format (FR-002)
    if not validate_email(user_data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )

    # Check if email already exists
    result = await session.exec(select(User).where(User.email == user_data.email))
    existing_user = result.first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Hash password (FR-003)
    hashed_password = hash_password(user_data.password)

    # Create new user
    new_user = User(
        email=user_data.email,
        hashed_password=hashed_password
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    # Generate JWT token (FR-004)
    access_token = create_access_token(new_user.id, new_user.email)

    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=new_user.id,
        email=new_user.email
    )


@router.post("/login", response_model=AuthResponse)
async def login(
    credentials: UserLogin,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    """
    Authenticate user and return JWT token.

    Implements:
    - FR-004: JWT token generation on successful login
    - FR-007: Rate limiting (max 5 attempts/minute/IP)

    Args:
        credentials: User login credentials (email, password)
        request: FastAPI request object (for IP address)
        session: Database session

    Returns:
        AuthResponse: JWT token and user info

    Raises:
        HTTPException: 401 if invalid credentials, 429 if rate limit exceeded
    """
    # Get client IP address
    client_ip = request.client.host if request.client else "unknown"

    # Check rate limit (FR-007)
    if not check_rate_limit(client_ip):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many login attempts. Please try again later."
        )

    # Find user by email
    result = await session.exec(select(User).where(User.email == credentials.email))
    user = result.first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token(user.id, user.email)

    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        email=user.email
    )
