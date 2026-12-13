from datetime import date

from sqlalchemy.orm import Session

from app.models.billing import Billing
from app.models.customer import Customer
from app.models.service_connection import ServiceConnection


def get_aging_report(db: Session):

    today = date.today()

    results = (
        db.query(
            Billing.bill_no,
            Billing.due_date,
            Billing.outstanding_balance,
            Customer.first_name,
            Customer.last_name,
            ServiceConnection.account_no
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
        .filter(
            Billing.outstanding_balance > 0
        )
        .order_by(
            Billing.due_date
        )
        .all()
    )

    details = []

    totals = {
        "current": 0,
        "days_30": 0,
        "days_60": 0,
        "days_90": 0,
        "over_120": 0
    }

    for row in results:

        amount = float(row.outstanding_balance)

        days_past_due = (
            today - row.due_date
        ).days

        if days_past_due <= 0:

            bucket = "CURRENT"

            totals["current"] += amount

        elif days_past_due <= 30:

            bucket = "30 DAYS"

            totals["days_30"] += amount

        elif days_past_due <= 60:

            bucket = "60 DAYS"

            totals["days_60"] += amount

        elif days_past_due <= 90:

            bucket = "90 DAYS"

            totals["days_90"] += amount

        else:

            bucket = "120+ DAYS"

            totals["over_120"] += amount

        details.append(
            {
                "bill_no": row.bill_no,
                "customer_name":
                    f"{row.first_name} {row.last_name}",
                "account_no": row.account_no,
                "days_past_due": days_past_due,
                "bucket": bucket,
                "amount": amount
            }
        )

    return {
        "current": totals["current"],
        "days_30": totals["days_30"],
        "days_60": totals["days_60"],
        "days_90": totals["days_90"],
        "over_120": totals["over_120"],
        "details": details
    }