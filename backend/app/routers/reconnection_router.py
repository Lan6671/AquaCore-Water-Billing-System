from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.reconnection import Reconnection

from app.schemas.reconnection_schema import (
    ReconnectionCreate
)

router = APIRouter(
    prefix="/reconnections",
    tags=["Reconnections"]
)


@router.get("/")
def get_reconnections(
    db: Session = Depends(get_db)
):
    return db.query(
        Reconnection
    ).all()


@router.get("/{reconnection_id}")
def get_reconnection(
    reconnection_id: int,
    db: Session = Depends(get_db)
):

    reconnection = db.query(
        Reconnection
    ).filter(
        Reconnection.reconnection_id
        == reconnection_id
    ).first()

    if not reconnection:
        raise HTTPException(
            status_code=404,
            detail="Reconnection not found"
        )

    return reconnection


@router.post("/")
def create_reconnection(
    reconnection: ReconnectionCreate,
    db: Session = Depends(get_db)
):

    new_reconnection = Reconnection(
        **reconnection.model_dump()
    )

    db.add(new_reconnection)

    db.commit()

    db.refresh(new_reconnection)

    return new_reconnection


@router.put("/{reconnection_id}")
def update_reconnection(
    reconnection_id: int,
    reconnection: ReconnectionCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(
        Reconnection
    ).filter(
        Reconnection.reconnection_id
        == reconnection_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Reconnection not found"
        )

    data = reconnection.model_dump()

    for key, value in data.items():
        setattr(existing, key, value)

    db.commit()

    db.refresh(existing)

    return existing


@router.delete("/{reconnection_id}")
def delete_reconnection(
    reconnection_id: int,
    db: Session = Depends(get_db)
):

    existing = db.query(
        Reconnection
    ).filter(
        Reconnection.reconnection_id
        == reconnection_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Reconnection not found"
        )

    db.delete(existing)

    db.commit()

    return {
        "message": "Reconnection deleted successfully"
    }