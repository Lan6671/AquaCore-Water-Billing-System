from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.billing_batch import BillingBatch

from app.schemas.billing_batch_schema import (
    BillingBatchCreate
)

router = APIRouter(
    prefix="/billing-batches",
    tags=["Billing Batches"]
)


@router.get("/")
def get_billing_batches(
    db: Session = Depends(get_db)
):
    return db.query(
        BillingBatch
    ).all()


@router.get("/{billing_batch_id}")
def get_billing_batch(
    billing_batch_id: int,
    db: Session = Depends(get_db)
):

    batch = db.query(
        BillingBatch
    ).filter(
        BillingBatch.billing_batch_id
        == billing_batch_id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=404,
            detail="Billing Batch not found"
        )

    return batch


@router.post("/")
def create_billing_batch(
    batch: BillingBatchCreate,
    db: Session = Depends(get_db)
):

    new_batch = BillingBatch(
        **batch.model_dump()
    )

    db.add(new_batch)

    db.commit()

    db.refresh(new_batch)

    return new_batch


@router.put("/{billing_batch_id}")
def update_billing_batch(
    billing_batch_id: int,
    batch: BillingBatchCreate,
    db: Session = Depends(get_db)
):

    existing_batch = db.query(
        BillingBatch
    ).filter(
        BillingBatch.billing_batch_id
        == billing_batch_id
    ).first()

    if not existing_batch:
        raise HTTPException(
            status_code=404,
            detail="Billing Batch not found"
        )

    data = batch.model_dump()

    for key, value in data.items():
        setattr(
            existing_batch,
            key,
            value
        )

    db.commit()

    db.refresh(existing_batch)

    return existing_batch


@router.delete("/{billing_batch_id}")
def delete_billing_batch(
    billing_batch_id: int,
    db: Session = Depends(get_db)
):

    existing_batch = db.query(
        BillingBatch
    ).filter(
        BillingBatch.billing_batch_id
        == billing_batch_id
    ).first()

    if not existing_batch:
        raise HTTPException(
            status_code=404,
            detail="Billing Batch not found"
        )

    db.delete(existing_batch)

    db.commit()

    return {
        "message":
        "Billing Batch deleted successfully"
    }