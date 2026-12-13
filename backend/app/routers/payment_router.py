from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.payment import Payment

from app.schemas.payment_schema import PaymentCreate
from app.services.payment_service import (
    allocate_payment
)


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.get("/")
def get_payments(
    db: Session = Depends(get_db)
):
    return db.query(Payment).all()


@router.get("/{payment_id}")
def get_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):

    payment = db.query(Payment).filter(
        Payment.payment_id == payment_id
    ).first()

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment


@router.post("/")
def create_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db)
):

    new_payment = Payment(
        **payment.model_dump()
    )

    db.add(new_payment)

    db.commit()

    db.refresh(new_payment)

    return new_payment


@router.put("/{payment_id}")
def update_payment(
    payment_id: int,
    payment: PaymentCreate,
    db: Session = Depends(get_db)
):

    existing_payment = db.query(
        Payment
    ).filter(
        Payment.payment_id == payment_id
    ).first()

    if not existing_payment:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    data = payment.model_dump()

    for key, value in data.items():
        setattr(existing_payment, key, value)

    db.commit()

    db.refresh(existing_payment)

    return existing_payment


@router.delete("/{payment_id}")
def delete_payment(
    payment_id: int,
    db: Session = Depends(get_db)
):

    existing_payment = db.query(
        Payment
    ).filter(
        Payment.payment_id == payment_id
    ).first()

    if not existing_payment:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    db.delete(existing_payment)

    db.commit()

    return {
        "message": "Payment deleted successfully"
    }
@router.post("/{payment_id}/allocate")
def allocate_payment_to_bills(
    payment_id: int,
    db: Session = Depends(get_db)
):
    return allocate_payment(
        payment_id,
        db
    )