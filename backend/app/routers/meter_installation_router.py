from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.meter_installation import (
    MeterInstallation
)

from app.schemas.meter_installation_schema import (
    MeterInstallationCreate
)

router = APIRouter(
    prefix="/meter-installations",
    tags=["Meter Installations"]
)


@router.get("/")
def get_meter_installations(
    db: Session = Depends(get_db)
):
    return db.query(
        MeterInstallation
    ).all()


@router.get("/{installation_id}")
def get_meter_installation(
    installation_id: int,
    db: Session = Depends(get_db)
):

    installation = db.query(
        MeterInstallation
    ).filter(
        MeterInstallation.installation_id
        == installation_id
    ).first()

    if not installation:
        raise HTTPException(
            status_code=404,
            detail="Meter Installation not found"
        )

    return installation


@router.post("/")
def create_meter_installation(
    installation: MeterInstallationCreate,
    db: Session = Depends(get_db)
):

    new_installation = MeterInstallation(
        **installation.model_dump()
    )

    db.add(new_installation)

    db.commit()

    db.refresh(new_installation)

    return new_installation


@router.put("/{installation_id}")
def update_meter_installation(
    installation_id: int,
    installation: MeterInstallationCreate,
    db: Session = Depends(get_db)
):

    existing_installation = db.query(
        MeterInstallation
    ).filter(
        MeterInstallation.installation_id
        == installation_id
    ).first()

    if not existing_installation:
        raise HTTPException(
            status_code=404,
            detail="Meter Installation not found"
        )

    data = installation.model_dump()

    for key, value in data.items():
        setattr(
            existing_installation,
            key,
            value
        )

    db.commit()

    db.refresh(
        existing_installation
    )

    return existing_installation


@router.delete("/{installation_id}")
def delete_meter_installation(
    installation_id: int,
    db: Session = Depends(get_db)
):

    existing_installation = db.query(
        MeterInstallation
    ).filter(
        MeterInstallation.installation_id
        == installation_id
    ).first()

    if not existing_installation:
        raise HTTPException(
            status_code=404,
            detail="Meter Installation not found"
        )

    db.delete(existing_installation)

    db.commit()

    return {
        "message":
        "Meter Installation deleted successfully"
    }