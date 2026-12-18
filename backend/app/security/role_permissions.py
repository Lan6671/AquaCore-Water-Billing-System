from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.models.role import Role
from app.security.auth_dependencies import get_current_user


def require_roles(*allowed_roles: str):

    def check_role(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ) -> User:

        role = db.query(Role).filter(
            Role.role_id == current_user.role_id,
            Role.is_active.is_(True),
        ).first()

        if role is None:
            raise HTTPException(
                status_code=403,
                detail="User role is unavailable",
            )

        if role.role_code not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Insufficient permissions",
            )

        return current_user

    return check_role