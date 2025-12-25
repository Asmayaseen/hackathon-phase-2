# [Task]: T013
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II

from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import os

# Password hashing context (bcrypt with 12 rounds)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT configuration
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", "your-secret-key-min-32-characters-long")
ALGORITHM = "HS256"
JWT_EXPIRATION_SECONDS = int(os.getenv("JWT_EXPIRATION", "86400"))  # 24 hours default


def hash_password(password: str) -> str:
    """
    Hash password using bcrypt.

    Implements FR-003: Password hashing before storage

    Args:
        password: Plain text password

    Returns:
        str: Bcrypt hashed password
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify password against hashed password.

    Args:
        plain_password: Plain text password from user input
        hashed_password: Hashed password from database

    Returns:
        bool: True if password matches, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(user_id: int, email: str) -> str:
    """
    Create JWT access token with user_id claim.

    Implements FR-004: JWT token generation with user_id

    Args:
        user_id: User ID to encode in token
        email: User email for reference

    Returns:
        str: JWT token string
    """
    expires_delta = timedelta(seconds=JWT_EXPIRATION_SECONDS)
    expire = datetime.utcnow() + expires_delta

    to_encode = {
        "sub": str(user_id),  # Subject: user ID
        "email": email,
        "exp": expire,  # Expiration time
        "iat": datetime.utcnow(),  # Issued at time
    }

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """
    Decode and verify JWT access token.

    Implements FR-005: JWT token verification

    Args:
        token: JWT token string

    Returns:
        dict: Decoded token payload with user_id and email

    Raises:
        JWTError: If token is invalid or expired
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as e:
        raise JWTError(f"Invalid token: {str(e)}")


def get_user_id_from_token(token: str) -> int:
    """
    Extract user_id from JWT token.

    Args:
        token: JWT token string

    Returns:
        int: User ID from token

    Raises:
        JWTError: If token is invalid or user_id missing
    """
    payload = decode_access_token(token)
    user_id = payload.get("sub")

    if user_id is None:
        raise JWTError("Token missing user ID")

    return int(user_id)
