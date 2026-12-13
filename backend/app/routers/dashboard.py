from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from datetime import date

from app.database.database import get_db

from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.billing import Billing
from app.models.payment import Payment


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):

    total_customers = db.query(
        func.count(Customer.customer_id)
    ).scalar()

    active_connections = db.query(
        func.count(
            ServiceConnection.service_connection_id
        )
    ).filter(
        ServiceConnection.is_active == True
    ).scalar()

    monthly_billing = db.query(
        func.coalesce(
            func.sum(
                Billing.total_amount_due
            ),
            0
        )
    ).scalar()

    monthly_collection = db.query(
        func.coalesce(
            func.sum(
                Payment.amount_paid
            ),
            0
        )
    ).scalar()

    return {
        "total_customers": total_customers,
        "active_connections": active_connections,
        "monthly_billing": float(monthly_billing),
        "monthly_collection": float(monthly_collection)
    }
@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):

    today = date.today()

    current_month = today.month
    current_year = today.year

    total_customers = db.query(
        func.count(Customer.customer_id)
    ).scalar()

    active_connections = db.query(
        func.count(
            ServiceConnection.service_connection_id
        )
    ).filter(
        ServiceConnection.is_active == True
    ).scalar()

    monthly_billing = db.query(
        func.coalesce(
            func.sum(
                Billing.total_amount_due
            ),
            0
        )
    ).filter(
        func.extract(
            "month",
            Billing.billing_date
        ) == current_month,
        func.extract(
            "year",
            Billing.billing_date
        ) == current_year
    ).scalar()

    monthly_collection = db.query(
        func.coalesce(
            func.sum(
                Payment.amount_paid
            ),
            0
        )
    ).filter(
        func.extract(
            "month",
            Payment.payment_date
        ) == current_month,
        func.extract(
            "year",
            Payment.payment_date
        ) == current_year
    ).scalar()

@router.get("/daily-collection")
def get_daily_collection(
        db: Session = Depends(get_db)
        ):

        results = (
        db.query(
            Payment.payment_date,
            func.sum(
                Payment.amount_paid
            ).label("total_amount")
        )
        .group_by(
            Payment.payment_date
        )
        .order_by(
            Payment.payment_date
        )
        .all()
    )

        return [
        {
            "date": row.payment_date,
            "amount": float(
                row.total_amount
            )
        }
        for row in results
    ]
from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from datetime import date

from app.database.database import get_db

from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.billing import Billing
from app.models.payment import Payment


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):

    total_customers = db.query(
        func.count(Customer.customer_id)
    ).scalar()

    active_connections = db.query(
        func.count(
            ServiceConnection.service_connection_id
        )
    ).filter(
        ServiceConnection.is_active == True
    ).scalar()

    monthly_billing = db.query(
        func.coalesce(
            func.sum(
                Billing.total_amount_due
            ),
            0
        )
    ).scalar()

    monthly_collection = db.query(
        func.coalesce(
            func.sum(
                Payment.amount_paid
            ),
            0
        )
    ).scalar()

    return {
        "total_customers": total_customers,
        "active_connections": active_connections,
        "monthly_billing": float(monthly_billing),
        "monthly_collection": float(monthly_collection)
    }
@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):

    today = date.today()

    current_month = today.month
    current_year = today.year

    total_customers = db.query(
        func.count(Customer.customer_id)
    ).scalar()

    active_connections = db.query(
        func.count(
            ServiceConnection.service_connection_id
        )
    ).filter(
        ServiceConnection.is_active == True
    ).scalar()

    monthly_billing = db.query(
        func.coalesce(
            func.sum(
                Billing.total_amount_due
            ),
            0
        )
    ).filter(
        func.extract(
            "month",
            Billing.billing_date
        ) == current_month,
        func.extract(
            "year",
            Billing.billing_date
        ) == current_year
    ).scalar()

    monthly_collection = db.query(
        func.coalesce(
            func.sum(
                Payment.amount_paid
            ),
            0
        )
    ).filter(
        func.extract(
            "month",
            Payment.payment_date
        ) == current_month,
        func.extract(
            "year",
            Payment.payment_date
        ) == current_year
    ).scalar()

@router.get("/daily-collection")
def get_daily_collection(
        db: Session = Depends(get_db)
        ):

        results = (
        db.query(
            Payment.payment_date,
            func.sum(
                Payment.amount_paid
            ).label("total_amount")
        )
        .group_by(
            Payment.payment_date
        )
        .order_by(
            Payment.payment_date
        )
        .all()
    )

        return [
        {
            "date": row.payment_date,
            "amount": float(
                row.total_amount
            )
        }
        for row in results
    ]

        return {
        "total_customers": total_customers,
        "active_connections": active_connections,
        "monthly_billing": float(monthly_billing),
        "monthly_collection": float(monthly_collection)
    }
@router.get("/recent-collections")
def get_recent_collections(
    db: Session = Depends(get_db)
):

    results = (
        db.query(
            Payment.payment_no,
            Customer.first_name,
            Customer.last_name,
            Payment.amount_paid
        )
        .join(
            Customer,
            Customer.customer_id == Payment.customer_id
        )
        .order_by(
            Payment.payment_date.desc(),
            Payment.payment_id.desc()
        )
        .limit(10)
        .all()
    )

    return [
        {
            "payment_no": row.payment_no,
            "customer_name": f"{row.first_name} {row.last_name}",
            "amount_paid": float(row.amount_paid)
        }
        for row in results
    ]
@router.get("/recent-billings")
def get_recent_billings(
    db: Session = Depends(get_db)
):

    results = (
        db.query(
            Billing.bill_no,
            Billing.total_amount_due,
            Billing.status_code,
            Customer.first_name,
            Customer.last_name
        )
        .join(
            ServiceConnection,
            ServiceConnection.service_connection_id
            == Billing.service_connection_id
        )
        .join(
            Customer,
            Customer.customer_id
            == ServiceConnection.customer_id
        )
        .order_by(
            Billing.billing_date.desc(),
            Billing.billing_id.desc()
        )
        .limit(10)
        .all()
    )

    return [
        {
            "bill_no": row.bill_no,
            "customer_name": f"{row.first_name} {row.last_name}",
            "amount_due": float(row.total_amount_due),
            "status": row.status_code
        }
        for row in results
    ]