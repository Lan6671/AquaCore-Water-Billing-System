from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.disconnection import Disconnection

from app.schemas.disconnection_schema import (
    DisconnectionCreate
)

router = APIRouter(
    prefix="/disconnections",
    tags=["Disconnections"]
)


@router.get("/")
def get_disconnections(
    db: Session = Depends(get_db)
):
    return db.query(
        Disconnection
    ).all()


@router.get("/{disconnection_id}")
def get_disconnection(
    disconnection_id: int,
    db: Session = Depends(get_db)
):

    record = db.query(
        Disconnection
    ).filter(
        Disconnection.disconnection_id
        == disconnection_id
    ).first()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Disconnection not found"
        )

    return record


@router.post("/")
def create_disconnection(
    disconnection: DisconnectionCreate,
    db: Session = Depends(get_db)
):

    new_record = Disconnection(
        **disconnection.model_dump()
    )

    db.add(new_record)

    db.commit()

    db.refresh(new_record)

    return new_record


@router.put("/{disconnection_id}")
def update_disconnection(
    disconnection_id: int,
    disconnection: DisconnectionCreate,
    db: Session = Depends(get_db)
):

    existing_record = db.query(
        Disconnection
    ).filter(
        Disconnection.disconnection_id
        == disconnection_id
    ).first()

    if not existing_record:
        raise HTTPException(
            status_code=404,
            detail="Disconnection not found"
        )

    data = disconnection.model_dump()

    for key, value in data.items():
        setattr(existing_record, key, value)

    db.commit()

    db.refresh(existing_record)

    return existing_record


@router.delete("/{disconnection_id}")
def delete_disconnection(
    disconnection_id: int,
    db: Session = Depends(get_db)
):

    existing_record = db.query(
        Disconnection
    ).filter(
        Disconnection.disconnection_id
        == disconnection_id
    ).first()

    if not existing_record:
        raise HTTPException(
            status_code=404,
            detail="Disconnection not found"
        )

    db.delete(existing_record)

    db.commit()

    return {
        "message": "Disconnection deleted successfully"
    }