from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.meter import Meter
from app.schemas.meter_schema import MeterCreate


router = APIRouter(
    prefix="/meters",
    tags=["Meters"]
)


@router.get("/")
def get_meters(
    db: Session = Depends(get_db)
):
    return db.query(Meter).all()


@router.get("/{meter_id}")
def get_meter(
    meter_id: int,
    db: Session = Depends(get_db)
):

    meter = db.query(Meter).filter(
        Meter.meter_id == meter_id
    ).first()

    if not meter:
        raise HTTPException(
            status_code=404,
            detail="Meter not found"
        )

    return meter


@router.post("/")
def create_meter(
    meter: MeterCreate,
    db: Session = Depends(get_db)
):

    new_meter = Meter(
        meter_serial_no=meter.meter_serial_no,
        meter_brand_id=meter.meter_brand_id,
        meter_size_id=meter.meter_size_id,
        meter_status_id=meter.meter_status_id,
        purchase_date=meter.purchase_date,
        initial_reading=meter.initial_reading,
        remarks=meter.remarks
    )

    db.add(new_meter)

    db.commit()

    db.refresh(new_meter)

    return new_meter


@router.put("/{meter_id}")
def update_meter(
    meter_id: int,
    meter: MeterCreate,
    db: Session = Depends(get_db)
):

    existing_meter = db.query(Meter).filter(
        Meter.meter_id == meter_id
    ).first()

    if not existing_meter:
        raise HTTPException(
            status_code=404,
            detail="Meter not found"
        )

    existing_meter.meter_serial_no = meter.meter_serial_no
    existing_meter.meter_brand_id = meter.meter_brand_id
    existing_meter.meter_size_id = meter.meter_size_id
    existing_meter.meter_status_id = meter.meter_status_id
    existing_meter.purchase_date = meter.purchase_date
    existing_meter.initial_reading = meter.initial_reading
    existing_meter.remarks = meter.remarks

    db.commit()

    db.refresh(existing_meter)

    return existing_meter


@router.delete("/{meter_id}")
def delete_meter(
    meter_id: int,
    db: Session = Depends(get_db)
):

    existing_meter = db.query(Meter).filter(
        Meter.meter_id == meter_id
    ).first()

    if not existing_meter:
        raise HTTPException(
            status_code=404,
            detail="Meter not found"
        )

    db.delete(existing_meter)

    db.commit()

    return {
        "message": "Meter deleted successfully"
    }