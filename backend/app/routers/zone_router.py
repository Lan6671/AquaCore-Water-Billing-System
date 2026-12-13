from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.zone import Zone
from app.schemas.zone_schema import ZoneCreate

router = APIRouter(
    prefix="/zones",
    tags=["Zones"]
)


@router.get("/")
def get_zones(
    db: Session = Depends(get_db)
):
    return db.query(Zone).all()


@router.get("/{zone_id}")
def get_zone(
    zone_id: int,
    db: Session = Depends(get_db)
):

    zone = db.query(Zone).filter(
        Zone.zone_id == zone_id
    ).first()

    if not zone:
        raise HTTPException(
            status_code=404,
            detail="Zone not found"
        )

    return zone


@router.post("/")
def create_zone(
    zone: ZoneCreate,
    db: Session = Depends(get_db)
):

    new_zone = Zone(
        zone_code=zone.zone_code,
        zone_name=zone.zone_name,
        reading_schedule_day=zone.reading_schedule_day,
        reading_sequence=zone.reading_sequence,
        billing_day=zone.billing_day
    )

    db.add(new_zone)
    db.commit()
    db.refresh(new_zone)

    return new_zone


@router.put("/{zone_id}")
def update_zone(
    zone_id: int,
    zone: ZoneCreate,
    db: Session = Depends(get_db)
):

    existing_zone = db.query(Zone).filter(
        Zone.zone_id == zone_id
    ).first()

    if not existing_zone:
        raise HTTPException(
            status_code=404,
            detail="Zone not found"
        )

    existing_zone.zone_code = zone.zone_code
    existing_zone.zone_name = zone.zone_name
    existing_zone.reading_schedule_day = zone.reading_schedule_day
    existing_zone.reading_sequence = zone.reading_sequence
    existing_zone.billing_day = zone.billing_day

    db.commit()
    db.refresh(existing_zone)

    return existing_zone


@router.delete("/{zone_id}")
def delete_zone(
    zone_id: int,
    db: Session = Depends(get_db)
):

    existing_zone = db.query(Zone).filter(
        Zone.zone_id == zone_id
    ).first()

    if not existing_zone:
        raise HTTPException(
            status_code=404,
            detail="Zone not found"
        )

    db.delete(existing_zone)
    db.commit()

    return {
        "message": "Zone deleted successfully"
    }