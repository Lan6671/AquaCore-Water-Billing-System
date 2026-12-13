from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.billing import Billing
from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.zone import Zone
from app.models.barangay import Barangay
from app.models.ledger_transaction import LedgerTransaction
from app.models.billing_detail import BillingDetail
from app.models.penalty import Penalty

def get_water_bill(
    billing_id: int,
    db: Session
):

    billing = db.query(
        Billing
    ).filter(
        Billing.billing_id == billing_id
    ).first()

    if not billing:
        raise Exception(
            "Billing not found"
        )

    service_connection = db.query(
        ServiceConnection
    ).filter(
        ServiceConnection.service_connection_id ==
        billing.service_connection_id
    ).first()

    if not service_connection:
        raise Exception(
            "Service connection not found"
        )

    customer = db.query(
        Customer
    ).filter(
        Customer.customer_id ==
        service_connection.customer_id
    ).first()

    zone = db.query(
        Zone
    ).filter(
        Zone.zone_id ==
        service_connection.zone_id
    ).first()

    barangay = db.query(
        Barangay
    ).filter(
        Barangay.barangay_id ==
        service_connection.barangay_id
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
        ).filter(
            LedgerTransaction.service_connection_id ==
            billing.service_connection_id
        ).scalar()
    )
    billing_details = db.query(
        BillingDetail
    ).filter(
        BillingDetail.billing_id ==
        billing.billing_id
    ).order_by(
        BillingDetail.line_no
    ).all()

    penalty = db.query(
        Penalty
    ).filter(
        Penalty.billing_id ==
        billing.billing_id
    ).first()

    customer_name = ""

    if customer:
        customer_name = (
            f"{customer.first_name} "
            f"{customer.last_name}"
        )

    return {
        "billing_id":
            billing.billing_id,

        "bill_no":
            billing.bill_no,

        "customer_no":
            customer.customer_no if customer else None,

        "customer_name":
            customer_name,

        "account_no":
            service_connection.account_no,

        "zone_code":
            zone.zone_code if zone else None,

        "zone_name":
            zone.zone_name if zone else None,

        "barangay":
            barangay.barangay_name if barangay else None,

        "billing_date":
            billing.billing_date,

        "due_date":
            billing.due_date,

        "service_connection_id":
            billing.service_connection_id,

        "previous_reading":
            billing.previous_reading,

        "current_reading":
            billing.current_reading,

        "consumption":
            billing.consumption,

        "minimum_charge":
            billing.minimum_charge,

        "water_charge":
            billing.water_charge,

        "penalty_amount":
            billing.penalty_amount,
        "penalty_id":
            penalty.penalty_id if penalty else None,

        "penalty_status":
            penalty.status_code if penalty else None,

        "penalty_generated_date":
            penalty.generated_date if penalty else None,

        "adjustment_amount":
            billing.adjustment_amount,

        "total_amount_due":
            billing.total_amount_due,

        "current_balance":
    current_balance,

"billing_details": [
    {
        "line_no":
            detail.line_no,

        "description":
            detail.description,

        "quantity":
            detail.quantity,

        "rate":
            detail.rate,

        "amount":
            detail.amount
    }
    for detail in billing_details
],

"status_code":
    billing.status_code
    }