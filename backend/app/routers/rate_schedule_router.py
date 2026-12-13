from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload

from app.database.database import get_db
from app.models.rate_schedule import RateSchedule

router = APIRouter(
    prefix="/rate-schedules",
    tags=["Rate Schedules"]
)


@router.get("/")
def get_rate_schedules(
    db: Session = Depends(get_db)
):

    result = db.execute(
        text("""
            SELECT
                rs.rate_schedule_id,
                cc.class_name AS customer_class,
                ms.size_name AS meter_size,
                rs.minimum_charge,
                rs.effective_date
            FROM master.rate_schedules rs
            INNER JOIN master.customer_classes cc
                ON cc.customer_class_id = rs.customer_class_id
            INNER JOIN master.meter_sizes ms
                ON ms.meter_size_id = rs.meter_size_id
            ORDER BY rs.rate_schedule_id
        """)
    )

    return result.mappings().all()


@router.get("/{rate_schedule_id}")
def get_rate_schedule(
    rate_schedule_id: int,
    db: Session = Depends(get_db)
):

    result = db.execute(
        text("""
            SELECT
                rs.rate_schedule_id,
                cc.class_name AS customer_class,
                ms.size_name AS meter_size,
                rs.minimum_charge,
                rs.effective_date
            FROM master.rate_schedules rs
            INNER JOIN master.customer_classes cc
                ON cc.customer_class_id = rs.customer_class_id
            INNER JOIN master.meter_sizes ms
                ON ms.meter_size_id = rs.meter_size_id
            WHERE rs.rate_schedule_id = :rate_schedule_id
        """),
        {
            "rate_schedule_id": rate_schedule_id
        }
    ).mappings().first()

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Rate schedule not found"
        )

    rate_schedule = (
        db.query(RateSchedule)
        .options(
            joinedload(
                RateSchedule.rate_details
            )
        )
        .filter(
            RateSchedule.rate_schedule_id == rate_schedule_id
        )
        .first()
    )

    return {
        "rate_schedule_id": result["rate_schedule_id"],
        "customer_class": result["customer_class"],
        "meter_size": result["meter_size"],
        "minimum_charge": result["minimum_charge"],
        "effective_date": result["effective_date"],
        "rate_details": rate_schedule.rate_details
    }