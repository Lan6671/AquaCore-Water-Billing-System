from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.role import Role
from app.schemas.login import LoginRequest
from app.security.passwords import verify_password
from app.security.jwt_tokens import create_access_token
from app.security.auth_dependencies import get_current_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    # Find user
    user = db.query(User).filter(
        User.username == request.username
    ).first()

    # Reject missing or inactive users
    if not user or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Verify bcrypt password
    if not verify_password(
        request.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Retrieve active role
    role = db.query(Role).filter(
        Role.role_id == user.role_id,
        Role.is_active.is_(True)
    ).first()

    if not role:
        raise HTTPException(
            status_code=403,
            detail="User role is unavailable"
        )

    # Generate JWT access token
    access_token = create_access_token(
        user_id=user.user_id
    )

    return {
        "success": True,
        "username": user.username,
        "role_id": user.role_id,
        "role_code": role.role_code,
        "role_name": role.role_name,
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "user_id": current_user.user_id,
        "username": current_user.username,
        "role_id": current_user.role_id,
        "is_active": current_user.is_active
    }