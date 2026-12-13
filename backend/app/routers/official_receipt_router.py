from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.official_receipt import (
    OfficialReceipt
)

from app.schemas.official_receipt_schema import (
    OfficialReceiptCreate
)
from app.models.payment import Payment
from app.models.payment_detail import PaymentDetail
from app.models.billing import Billing
from app.models.customer import Customer

router = APIRouter(
    prefix="/official-receipts",
    tags=["Official Receipts"]
)


@router.get("/")
def get_official_receipts(
    db: Session = Depends(get_db)
):
    return db.query(
        OfficialReceipt
    ).all()
@router.get("/by-or-no/{or_no}")
def get_official_receipt_by_or_no(
    or_no: str,
    db: Session = Depends(get_db)
):
    receipt = db.query(
        OfficialReceipt
    ).filter(
        OfficialReceipt.or_no == or_no
    ).first()

    if not receipt:
        raise HTTPException(
            status_code=404,
            detail="Official Receipt not found"
        )

    return receipt


@router.get("/details/{or_no}")
def get_receipt_details(
    or_no: str,
    db: Session = Depends(get_db)
):
    result = (
        db.query(
            OfficialReceipt, 
            Payment,
            PaymentDetail,
            Billing,
            Customer
        )
        .join(
            Payment,
            Payment.payment_id == OfficialReceipt.payment_id
        )
        .join(
            PaymentDetail,
            PaymentDetail.payment_id == Payment.payment_id
        )
        .join(
            Billing,
            Billing.billing_id == PaymentDetail.billing_id
        )
        .join(
            Customer,
            Customer.customer_id == Payment.customer_id
        )
        .filter(
            OfficialReceipt.or_no == or_no
        )
        .first()
    )

    return {
        "or_no": result[0].or_no,
        "or_date": result[0].or_date,
        "customer_no": result[4].customer_no,
        "customer_name": (
            f"{result[4].first_name} {result[4].last_name}"
        ),
        "bill_no": result[3].bill_no,
        "penalty_amount": float(
            result[3].penalty_amount or 0
        ),
        "total_amount_due": float(
            result[3].total_amount_due or 0
        ),
        "or_amount": float(
            result[0].or_amount or 0
        )
    }

@router.get("/{receipt_id}")
def get_official_receipt(
    receipt_id: int,
    db: Session = Depends(get_db)
):

    receipt = db.query(
        OfficialReceipt
    ).filter(
        OfficialReceipt.receipt_id == receipt_id
    ).first()

    if not receipt:
        raise HTTPException(
            status_code=404,
            detail="Official Receipt not found"
        )

    return receipt


@router.post("/")
def create_official_receipt(
    receipt: OfficialReceiptCreate,
    db: Session = Depends(get_db)
):

    new_receipt = OfficialReceipt(
        **receipt.model_dump()
    )

    db.add(new_receipt)

    db.commit()

    db.refresh(new_receipt)

    return new_receipt


@router.put("/{receipt_id}")
def update_official_receipt(
    receipt_id: int,
    receipt: OfficialReceiptCreate,
    db: Session = Depends(get_db)
):

    existing_receipt = db.query(
        OfficialReceipt
    ).filter(
        OfficialReceipt.receipt_id == receipt_id
    ).first()

    if not existing_receipt:
        raise HTTPException(
            status_code=404,
            detail="Official Receipt not found"
        )

    data = receipt.model_dump()

    for key, value in data.items():
        setattr(existing_receipt, key, value)

    db.commit()

    db.refresh(existing_receipt)

    return existing_receipt


@router.delete("/{receipt_id}")
def delete_official_receipt(
    receipt_id: int,
    db: Session = Depends(get_db)
):

    existing_receipt = db.query(
        OfficialReceipt
    ).filter(
        OfficialReceipt.receipt_id == receipt_id
    ).first()

    if not existing_receipt:
        raise HTTPException(
            status_code=404,
            detail="Official Receipt not found"
        )

    db.delete(existing_receipt)

    db.commit()

    return {
        "message": "Official Receipt deleted successfully"
    }