from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.meter_reading import MeterReading

from app.schemas.meter_reading_schema import (
    MeterReadingCreate
)

router = APIRouter(
    prefix="/meter-readings",
    tags=["Meter Readings"]
)


@router.get("/")
def get_meter_readings(
    db: Session = Depends(get_db)
):
    return db.query(
        MeterReading
    ).all()


@router.get("/{reading_id}")
def get_meter_reading(
    reading_id: int,
    db: Session = Depends(get_db)
):

    reading = db.query(
        MeterReading
    ).filter(
        MeterReading.reading_id == reading_id
    ).first()

    if not reading:
        raise HTTPException(
            status_code=404,
            detail="Meter Reading not found"
        )

    return reading


@router.post("/")
def create_meter_reading(
    reading: MeterReadingCreate,
    db: Session = Depends(get_db)
):

    consumption = (
        reading.current_reading
        - reading.previous_reading
    )

    new_reading = MeterReading(
        reading_batch_id=reading.reading_batch_id,
        service_connection_id=reading.service_connection_id,
        meter_id=reading.meter_id,
        reading_date=reading.reading_date,
        previous_reading=reading.previous_reading,
        current_reading=reading.current_reading,
        consumption=consumption,
        reading_source=reading.reading_source,
        reading_status=reading.reading_status,
        remarks=reading.remarks,
        gps_latitude=reading.gps_latitude,
        gps_longitude=reading.gps_longitude,
        photo_path=reading.photo_path
    )

    db.add(new_reading)

    db.commit()

    db.refresh(new_reading)

    return new_reading


@router.put("/{reading_id}")
def update_meter_reading(
    reading_id: int,
    reading: MeterReadingCreate,
    db: Session = Depends(get_db)
):

    existing_reading = db.query(
        MeterReading
    ).filter(
        MeterReading.reading_id == reading_id
    ).first()

    if not existing_reading:
        raise HTTPException(
            status_code=404,
            detail="Meter Reading not found"
        )

    consumption = (
        reading.current_reading
        - reading.previous_reading
    )

    existing_reading.reading_batch_id = reading.reading_batch_id
    existing_reading.service_connection_id = reading.service_connection_id
    existing_reading.meter_id = reading.meter_id

    existing_reading.reading_date = reading.reading_date

    existing_reading.previous_reading = reading.previous_reading
    existing_reading.current_reading = reading.current_reading

    existing_reading.consumption = consumption

    existing_reading.reading_source = reading.reading_source
    existing_reading.reading_status = reading.reading_status

    existing_reading.remarks = reading.remarks

    existing_reading.gps_latitude = reading.gps_latitude
    existing_reading.gps_longitude = reading.gps_longitude

    existing_reading.photo_path = reading.photo_path

    db.commit()

    db.refresh(existing_reading)

    return existing_reading


@router.delete("/{reading_id}")
def delete_meter_reading(
    reading_id: int,
    db: Session = Depends(get_db)
):

    existing_reading = db.query(
        MeterReading
    ).filter(
        MeterReading.reading_id == reading_id
    ).first()

    if not existing_reading:
        raise HTTPException(
            status_code=404,
            detail="Meter Reading not found"
        )

    db.delete(existing_reading)

    db.commit()

    return {
        "message": "Meter Reading deleted successfully"
    }