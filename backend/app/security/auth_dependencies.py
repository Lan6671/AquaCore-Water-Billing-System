import jwt

from fastapi import Depends, HTTPException
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials,
)
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.role import Role
from app.security.jwt_tokens import verify_access_token


bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(
        bearer_scheme
    ),
    db: Session = Depends(get_db),
) -> User:

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        payload = verify_access_token(
            credentials.credentials
        )

        user_id = int(payload["sub"])

        if user_id <= 0:
            raise ValueError("Invalid user ID")

    except (
        jwt.InvalidTokenError,
        ValueError,
        TypeError,
        KeyError,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = db.query(User).filter(
        User.user_id == user_id,
        User.is_active.is_(True),
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User is unavailable",
            headers={"WWW-Authenticate": "Bearer"},
        )

    role = db.query(Role).filter(
        Role.role_id == user.role_id,
        Role.is_active.is_(True),
    ).first()

    if role is None:
        raise HTTPException(
            status_code=403,
            detail="User role is unavailable",
        )

    return user