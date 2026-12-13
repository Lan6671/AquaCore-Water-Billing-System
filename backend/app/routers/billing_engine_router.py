from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.services.billing_engine_service import (
    generate_billing_batch
)

router = APIRouter(
    prefix="/billing-engine",
    tags=["Billing Engine"]
)


@router.post("/generate/{billing_batch_id}")
def execute_generation(
    billing_batch_id: int,
    db: Session = Depends(get_db)
):

    return generate_billing_batch(
        billing_batch_id,
        db
    )
