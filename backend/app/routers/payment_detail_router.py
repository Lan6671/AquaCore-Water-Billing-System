from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.payment_detail import (
    PaymentDetail
)

from app.schemas.payment_detail_schema import (
    PaymentDetailCreate
)

router = APIRouter(
    prefix="/payment-details",
    tags=["Payment Details"]
)


@router.get("/")
def get_payment_details(
    db: Session = Depends(get_db)
):
    return db.query(
        PaymentDetail
    ).all()


@router.get("/{payment_detail_id}")
def get_payment_detail(
    payment_detail_id: int,
    db: Session = Depends(get_db)
):

    detail = db.query(
        PaymentDetail
    ).filter(
        PaymentDetail.payment_detail_id
        == payment_detail_id
    ).first()

    if not detail:
        raise HTTPException(
            status_code=404,
            detail="Payment Detail not found"
        )

    return detail


@router.post("/")
def create_payment_detail(
    detail: PaymentDetailCreate,
    db: Session = Depends(get_db)
):

    new_detail = PaymentDetail(
        **detail.model_dump()
    )

    db.add(new_detail)

    db.commit()

    db.refresh(new_detail)

    return new_detail


@router.put("/{payment_detail_id}")
def update_payment_detail(
    payment_detail_id: int,
    detail: PaymentDetailCreate,
    db: Session = Depends(get_db)
):

    existing_detail = db.query(
        PaymentDetail
    ).filter(
        PaymentDetail.payment_detail_id
        == payment_detail_id
    ).first()

    if not existing_detail:
        raise HTTPException(
            status_code=404,
            detail="Payment Detail not found"
        )

    existing_detail.payment_id = detail.payment_id
    existing_detail.billing_id = detail.billing_id
    existing_detail.amount_applied = detail.amount_applied

    db.commit()

    db.refresh(existing_detail)

    return existing_detail


@router.delete("/{payment_detail_id}")
def delete_payment_detail(
    payment_detail_id: int,
    db: Session = Depends(get_db)
):

    existing_detail = db.query(
        PaymentDetail
    ).filter(
        PaymentDetail.payment_detail_id
        == payment_detail_id
    ).first()

    if not existing_detail:
        raise HTTPException(
            status_code=404,
            detail="Payment Detail not found"
        )

    db.delete(existing_detail)

    db.commit()

    return {
        "message":
        "Payment Detail deleted successfully"
    }
