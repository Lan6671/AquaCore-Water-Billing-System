from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.service_connection import ServiceConnection

from app.schemas.service_connection_schema import (
    ServiceConnectionCreate
)

router = APIRouter(
    prefix="/service-connections",
    tags=["Service Connections"]
)


@router.get("/")
def get_service_connections(
    db: Session = Depends(get_db)
):
    return db.query(ServiceConnection).all()


@router.get("/{service_connection_id}")
def get_service_connection(
    service_connection_id: int,
    db: Session = Depends(get_db)
):

    record = db.query(ServiceConnection).filter(
        ServiceConnection.service_connection_id
        == service_connection_id
    ).first()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Service Connection not found"
        )

    return record


@router.post("/")
def create_service_connection(
    service_connection: ServiceConnectionCreate,
    db: Session = Depends(get_db)
):

    new_record = ServiceConnection(
        **service_connection.model_dump()
    )

    db.add(new_record)

    db.commit()

    db.refresh(new_record)

    return new_record


@router.put("/{service_connection_id}")
def update_service_connection(
    service_connection_id: int,
    service_connection: ServiceConnectionCreate,
    db: Session = Depends(get_db)
):

    existing_record = db.query(
        ServiceConnection
    ).filter(
        ServiceConnection.service_connection_id
        == service_connection_id
    ).first()

    if not existing_record:
        raise HTTPException(
            status_code=404,
            detail="Service Connection not found"
        )

    data = service_connection.model_dump()

    for key, value in data.items():
        setattr(existing_record, key, value)

    db.commit()

    db.refresh(existing_record)

    return existing_record


@router.delete("/{service_connection_id}")
def delete_service_connection(
    service_connection_id: int,
    db: Session = Depends(get_db)
):

    existing_record = db.query(
        ServiceConnection
    ).filter(
        ServiceConnection.service_connection_id
        == service_connection_id
    ).first()

    if not existing_record:
        raise HTTPException(
            status_code=404,
            detail="Service Connection not found"
        )

    db.delete(existing_record)

    db.commit()

    return {
        "message":
        "Service Connection deleted successfully"
    }