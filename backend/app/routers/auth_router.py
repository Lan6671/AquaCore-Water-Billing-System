from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.role import Role
from app.schemas.login import LoginRequest
from app.security.passwords import verify_password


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

    return {
        "success": True,
        "username": user.username,
        "role_id": user.role_id,
        "role_code": role.role_code,
        "role_name": role.role_name
    }