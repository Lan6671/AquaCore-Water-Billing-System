from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.billing import Billing

from app.schemas.billing_schema import BillingCreate
from app.services.water_bill_service import (
    get_water_bill
)


router = APIRouter(
    prefix="/billings",
    tags=["Billings"]
)


@router.get("/")
def get_billings(
    db: Session = Depends(get_db)
):
    return db.query(Billing).all()

@router.get("/{billing_id}/water-bill")
def get_billing_water_bill(
    billing_id: int,
    db: Session = Depends(get_db)
):

    return get_water_bill(
        billing_id,
        db
    )
@router.get("/{billing_id}")
def get_billing(
    billing_id: int,
    db: Session = Depends(get_db)
):

    billing = db.query(Billing).filter(
        Billing.billing_id == billing_id
    ).first()

    if not billing:
        raise HTTPException(
            status_code=404,
            detail="Billing not found"
        )

    return billing


@router.post("/")
def create_billing(
    billing: BillingCreate,
    db: Session = Depends(get_db)
):

    total_amount_due = (
        billing.minimum_charge
        + billing.water_charge
        + billing.penalty_amount
        + billing.adjustment_amount
    )

    new_billing = Billing(
        billing_batch_id=billing.billing_batch_id,
        service_connection_id=billing.service_connection_id,
        reading_id=billing.reading_id,

        bill_no=billing.bill_no,

        billing_date=billing.billing_date,
        due_date=billing.due_date,

        previous_reading=billing.previous_reading,
        current_reading=billing.current_reading,
        consumption=billing.consumption,

        minimum_charge=billing.minimum_charge,
        water_charge=billing.water_charge,
        penalty_amount=billing.penalty_amount,
        adjustment_amount=billing.adjustment_amount,

        total_amount_due=total_amount_due,

        status_code=billing.status_code,
        remarks=billing.remarks
    )

    db.add(new_billing)
    db.commit()
    db.refresh(new_billing)

    return new_billing


@router.put("/{billing_id}")
def update_billing(
    billing_id: int,
    billing: BillingCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(Billing).filter(
        Billing.billing_id == billing_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Billing not found"
        )

    total_amount_due = (
        billing.minimum_charge
        + billing.water_charge
        + billing.penalty_amount
        + billing.adjustment_amount
    )

    existing.billing_batch_id = billing.billing_batch_id
    existing.service_connection_id = billing.service_connection_id
    existing.reading_id = billing.reading_id

    existing.bill_no = billing.bill_no

    existing.billing_date = billing.billing_date
    existing.due_date = billing.due_date

    existing.previous_reading = billing.previous_reading
    existing.current_reading = billing.current_reading
    existing.consumption = billing.consumption

    existing.minimum_charge = billing.minimum_charge
    existing.water_charge = billing.water_charge
    existing.penalty_amount = billing.penalty_amount
    existing.adjustment_amount = billing.adjustment_amount

    existing.total_amount_due = total_amount_due

    existing.status_code = billing.status_code
    existing.remarks = billing.remarks

    db.commit()
    db.refresh(existing)

    return existing


@router.delete("/{billing_id}")
def delete_billing(
    billing_id: int,
    db: Session = Depends(get_db)
):

    existing = db.query(Billing).filter(
        Billing.billing_id == billing_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Billing not found"
        )

    db.delete(existing)
    db.commit()

    return {
        "message": "Billing deleted successfully"
    }