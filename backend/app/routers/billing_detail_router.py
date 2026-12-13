from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.billing_detail import BillingDetail

from app.schemas.billing_detail_schema import (
    BillingDetailCreate
)

router = APIRouter(
    prefix="/billing-details",
    tags=["Billing Details"]
)


@router.get("/")
def get_billing_details(
    db: Session = Depends(get_db)
):
    return db.query(
        BillingDetail
    ).all()


@router.get("/{billing_detail_id}")
def get_billing_detail(
    billing_detail_id: int,
    db: Session = Depends(get_db)
):

    detail = db.query(
        BillingDetail
    ).filter(
        BillingDetail.billing_detail_id
        == billing_detail_id
    ).first()

    if not detail:
        raise HTTPException(
            status_code=404,
            detail="Billing Detail not found"
        )

    return detail


@router.post("/")
def create_billing_detail(
    detail: BillingDetailCreate,
    db: Session = Depends(get_db)
):

    new_detail = BillingDetail(
        **detail.model_dump()
    )

    db.add(new_detail)

    db.commit()

    db.refresh(new_detail)

    return new_detail


@router.put("/{billing_detail_id}")
def update_billing_detail(
    billing_detail_id: int,
    detail: BillingDetailCreate,
    db: Session = Depends(get_db)
):

    existing_detail = db.query(
        BillingDetail
    ).filter(
        BillingDetail.billing_detail_id
        == billing_detail_id
    ).first()

    if not existing_detail:
        raise HTTPException(
            status_code=404,
            detail="Billing Detail not found"
        )

    data = detail.model_dump()

    for key, value in data.items():
        setattr(
            existing_detail,
            key,
            value
        )

    db.commit()

    db.refresh(existing_detail)

    return existing_detail


@router.delete("/{billing_detail_id}")
def delete_billing_detail(
    billing_detail_id: int,
    db: Session = Depends(get_db)
):

    existing_detail = db.query(
        BillingDetail
    ).filter(
        BillingDetail.billing_detail_id
        == billing_detail_id
    ).first()

    if not existing_detail:
        raise HTTPException(
            status_code=404,
            detail="Billing Detail not found"
        )

    db.delete(existing_detail)

    db.commit()

    return {
        "message":
        "Billing Detail deleted successfully"
    }