from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.customer_credit import (
    CustomerCredit
)

from app.schemas.customer_credit_schema import (
    CustomerCreditCreate
)

router = APIRouter(
    prefix="/customer-credits",
    tags=["Customer Credits"]
)


@router.get("/")
def get_customer_credits(
    db: Session = Depends(get_db)
):
    return db.query(
        CustomerCredit
    ).all()


@router.get("/{credit_id}")
def get_customer_credit(
    credit_id: int,
    db: Session = Depends(get_db)
):

    credit = db.query(
        CustomerCredit
    ).filter(
        CustomerCredit.credit_id == credit_id
    ).first()

    if not credit:
        raise HTTPException(
            status_code=404,
            detail="Customer Credit not found"
        )

    return credit


@router.post("/")
def create_customer_credit(
    credit: CustomerCreditCreate,
    db: Session = Depends(get_db)
):

    new_credit = CustomerCredit(
        customer_id=credit.customer_id,
        amount=credit.amount,
        remaining_amount=credit.amount,
        credit_date=credit.credit_date,
        reference_no=credit.reference_no,
        remarks=credit.remarks
    )

    db.add(new_credit)

    db.commit()

    db.refresh(new_credit)

    return new_credit


@router.put("/{credit_id}")
def update_customer_credit(
    credit_id: int,
    credit: CustomerCreditCreate,
    db: Session = Depends(get_db)
):

    existing_credit = db.query(
        CustomerCredit
    ).filter(
        CustomerCredit.credit_id == credit_id
    ).first()

    if not existing_credit:
        raise HTTPException(
            status_code=404,
            detail="Customer Credit not found"
        )

    existing_credit.customer_id = credit.customer_id
    existing_credit.amount = credit.amount
    existing_credit.credit_date = credit.credit_date
    existing_credit.reference_no = credit.reference_no
    existing_credit.remarks = credit.remarks

    db.commit()

    db.refresh(existing_credit)

    return existing_credit


@router.delete("/{credit_id}")
def delete_customer_credit(
    credit_id: int,
    db: Session = Depends(get_db)
):

    existing_credit = db.query(
        CustomerCredit
    ).filter(
        CustomerCredit.credit_id == credit_id
    ).first()

    if not existing_credit:
        raise HTTPException(
            status_code=404,
            detail="Customer Credit not found"
        )

    db.delete(existing_credit)

    db.commit()

    return {
        "message": "Customer Credit deleted successfully"
    }