from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.role import Role
from app.schemas.login import LoginRequest

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == request.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username"
        )

    if user.password_hash != request.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )
    role = db.query(Role).filter(
    Role.role_id == user.role_id
        ).first()

    return {
        "success": True,
        "username": user.username,
        "role_id": user.role_id,
        "role_code": role.role_code,
        "role_name": role.role_name
    }