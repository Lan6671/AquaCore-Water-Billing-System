from fastapi import APIRouter
from fastapi import Depends
from fastapi import Query
from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy import or_
from sqlalchemy import func

from app.database.database import get_db

from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.ledger_transaction import LedgerTransaction

from app.models.zone import Zone
from app.models.customer_class import CustomerClass
from app.models.meter_size import MeterSize
from app.models.billing import Billing


router = APIRouter(
    prefix="/cashier",
    tags=["Cashier"]
)


@router.get("/customer-search")
def customer_search(
    search_by: str = Query(...),
    keyword: str = Query(...),
    db: Session = Depends(get_db)
):

    query = db.query(Customer)

    if search_by == "customerNo":

        query = query.filter(
            Customer.customer_no.ilike(
                f"%{keyword}%"
            )
        )

    elif search_by == "customerName":

        query = query.filter(
            or_(
                Customer.first_name.ilike(
                    f"%{keyword}%"
                ),
                Customer.last_name.ilike(
                    f"%{keyword}%"
                )
            )
        )

    customers = query.limit(50).all()

    results = []

    for customer in customers:

        service_connection = db.query(
            ServiceConnection
        ).filter(
            ServiceConnection.customer_id ==
            customer.customer_id
        ).first()

        results.append(
            {
                "customer_id": customer.customer_id,

                "service_connection_id":
                    service_connection.service_connection_id
                    if service_connection else None,

                "customer_no":
                    customer.customer_no,

                "customer_name":
                    (
                        f"{customer.first_name or ''} "
                        f"{customer.last_name or ''}"
                    ).strip(),

                "status":
                    customer.status
            }
        )

    return results


@router.get("/customer-summary/{customer_id}")
def customer_summary(
    customer_id: int,
    db: Session = Depends(get_db)
):

    customer = db.query(
        Customer
    ).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    service_connection = db.query(
        ServiceConnection
    ).filter(
        ServiceConnection.customer_id ==
        customer_id
    ).first()

    if not service_connection:
        raise HTTPException(
            status_code=404,
            detail="Service connection not found"
        )

    zone = db.query(
        Zone
    ).filter(
        Zone.zone_id ==
        service_connection.zone_id
    ).first()

    customer_class = db.query(
        CustomerClass
    ).filter(
        CustomerClass.customer_class_id ==
        service_connection.customer_class_id
    ).first()

    meter_size = db.query(
        MeterSize
    ).filter(
        MeterSize.meter_size_id ==
        service_connection.meter_size_id
    ).first()
    open_billing = db.query(
        Billing
        ).filter(
            Billing.service_connection_id ==
            service_connection.service_connection_id,
            Billing.status_code == "OPEN"
        ).first()

    current_balance = (
        db.query(
            func.coalesce(
                func.sum(
                    LedgerTransaction.debit_amount
                ),
                0
            )
            -
            func.coalesce(
                func.sum(
                    LedgerTransaction.credit_amount
                ),
                0
            )
        )
        .filter(
            LedgerTransaction.service_connection_id
            ==
            service_connection.service_connection_id
        )
        .scalar()
    )

    return {
        "customer_id":
            customer.customer_id,

        "service_connection_id":
            service_connection.service_connection_id,

        "customer_no":
            customer.customer_no,

        "customer_name":
            (
                f"{customer.first_name or ''} "
                f"{customer.last_name or ''}"
            ).strip(),

        "status":
            customer.status,

        "zone_name":
            zone.zone_name
            if zone else "",

        "customer_class":
            customer_class.class_name
            if customer_class else "",

        "meter_size":
            meter_size.size_name
            if meter_size else "",

        "rate_basis":
            customer_class.class_name
            if customer_class else "",

        "billing_id":
            open_billing.billing_id
            if open_billing else None,

        "bill_no":
            open_billing.bill_no
            if open_billing else "",

        "current_balance":
            float(current_balance or 0)
    }