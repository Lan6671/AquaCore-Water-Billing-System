from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.penalty import Penalty

from app.schemas.penalty_schema import (
    PenaltyCreate
)
from app.services.penalty_service import (
    generate_penalties
)
from app.models.billing import Billing
from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.zone import Zone
from app.models.customer_class import CustomerClass
from app.models.meter_size import MeterSize

router = APIRouter(
    prefix="/penalties",
    tags=["Penalties"]
)


@router.get("/")
def get_penalties(
    db: Session = Depends(get_db)
):
    return db.query(Penalty).all()


@router.get("/{penalty_id}")
def get_penalty(
    penalty_id: int,
    db: Session = Depends(get_db)
):

    penalty = db.query(
        Penalty
    ).filter(
        Penalty.penalty_id == penalty_id
    ).first()

    if not penalty:
        raise HTTPException(
            status_code=404,
            detail="Penalty not found"
        )

    return penalty


@router.post("/")
def create_penalty(
    penalty: PenaltyCreate,
    db: Session = Depends(get_db)
):

    penalty_amount = (
        penalty.base_amount *
        penalty.penalty_rate
    )

    new_penalty = Penalty(
        billing_id=penalty.billing_id,
        billing_month=penalty.billing_month,
        billing_year=penalty.billing_year,
        base_amount=penalty.base_amount,
        penalty_rate=penalty.penalty_rate,
        penalty_amount=penalty_amount,
        generated_date=penalty.generated_date,
        status_code=penalty.status_code,
        remarks=penalty.remarks
    )

    db.add(new_penalty)

    db.commit()

    db.refresh(new_penalty)

    return new_penalty


@router.put("/{penalty_id}")
def update_penalty(
    penalty_id: int,
    penalty: PenaltyCreate,
    db: Session = Depends(get_db)
):

    existing_penalty = db.query(
        Penalty
    ).filter(
        Penalty.penalty_id == penalty_id
    ).first()

    if not existing_penalty:
        raise HTTPException(
            status_code=404,
            detail="Penalty not found"
        )

    penalty_amount = (
        penalty.base_amount *
        penalty.penalty_rate
    )

    existing_penalty.billing_id = penalty.billing_id

    existing_penalty.billing_month = penalty.billing_month
    existing_penalty.billing_year = penalty.billing_year

    existing_penalty.base_amount = penalty.base_amount
    existing_penalty.penalty_rate = penalty.penalty_rate
    existing_penalty.penalty_amount = penalty_amount

    existing_penalty.generated_date = penalty.generated_date

    existing_penalty.status_code = penalty.status_code
    existing_penalty.remarks = penalty.remarks

    db.commit()

    db.refresh(existing_penalty)

    return existing_penalty


@router.delete("/{penalty_id}")
def delete_penalty(
    penalty_id: int,
    db: Session = Depends(get_db)
):

    existing_penalty = db.query(
        Penalty
    ).filter(
        Penalty.penalty_id == penalty_id
    ).first()

    if not existing_penalty:
        raise HTTPException(
            status_code=404,
            detail="Penalty not found"
        )

    db.delete(existing_penalty)

    db.commit()

    return {
        "message": "Penalty deleted successfully"
    }
@router.post("/generate")
def generate_penalty_records(
    db: Session = Depends(get_db)
):
    return generate_penalties(db)

@router.put("/status/{penalty_id}/{status_code}")
def update_penalty_status(
    penalty_id: int,
    status_code: str,
    db: Session = Depends(get_db)
):

    penalty = db.query(
        Penalty
    ).filter(
        Penalty.penalty_id ==
        penalty_id
    ).first()

    if not penalty:
        raise HTTPException(
            status_code=404,
            detail="Penalty not found"
        )

    penalty.status_code = (
        status_code.upper()
    )

    db.commit()

    db.refresh(
        penalty
    )

    return penalty
@router.get("/report/summary")
def penalty_report_summary(
    db: Session = Depends(get_db)
):

    penalties = db.query(
        Penalty
    ).all()

    total_penalties = len(
        penalties
    )

    total_base_amount = sum(
        float(p.base_amount)
        for p in penalties
    )

    total_penalty_amount = sum(
        float(p.penalty_amount)
        for p in penalties
    )

    return {
        "total_records":
            total_penalties,

        "total_base_amount":
            total_base_amount,

        "total_penalty_amount":
            total_penalty_amount
    }
@router.get("/report/details")
def penalty_report_details(
    db: Session = Depends(get_db)
):

    rows = (
        db.query(
            Penalty,
            Billing,
            ServiceConnection,
            Customer,
            Zone,
            CustomerClass,
            MeterSize
        )
        .join(
            Billing,
            Billing.billing_id == Penalty.billing_id
        )
        .join(
            ServiceConnection,
            ServiceConnection.service_connection_id ==
            Billing.service_connection_id
        )
        .join(
            Customer,
            Customer.customer_id ==
            ServiceConnection.customer_id
        )
        .join(
            Zone,
            Zone.zone_id ==
            ServiceConnection.zone_id
        )
        .join(
            CustomerClass,
            CustomerClass.customer_class_id ==
            ServiceConnection.customer_class_id
        )
        .join(
            MeterSize,
            MeterSize.meter_size_id ==
            ServiceConnection.meter_size_id
        )
        .order_by(
            Penalty.generated_date.desc(),
            Penalty.penalty_id.desc()
        )
        .all()
    )

    results = []

    for (
        penalty,
        billing,
        service_connection,
        customer,
        zone,
        customer_class,
        meter_size
    ) in rows:

        customer_name = (
            f"{customer.last_name}, "
            f"{customer.first_name}"
        )

        results.append(
            {
                "penalty_id":
                    penalty.penalty_id,

                "billing_id":
                    billing.billing_id,

                "bill_no":
                    billing.bill_no,

                "customer_no":
                    customer.customer_no,

                "customer_name":
                    customer_name,

                "account_no":
                    f"{zone.zone_name} - "
                    f"{customer_class.class_code} - "
                    f"{meter_size.size_name} - "
                    f"{customer.customer_no[-4:]}",

                "zone":
                    zone.zone_name,

                "billing_date":
                    billing.billing_date,

                "due_date":
                    billing.due_date,

                "total_amount_due":
                    float(
                        billing.total_amount_due or 0
                    ),

                "outstanding_balance":
                    float(
                        billing.outstanding_balance or 0
                    ),

                "base_amount":
                    float(
                        penalty.base_amount
                    ),

                "penalty_rate":
                    float(
                        penalty.penalty_rate
                    ),

                "penalty_amount":
                    float(
                        penalty.penalty_amount
                    ),

                "generated_date":
                    penalty.generated_date,

                "status_code":
                    penalty.status_code
            }
        )

    return results