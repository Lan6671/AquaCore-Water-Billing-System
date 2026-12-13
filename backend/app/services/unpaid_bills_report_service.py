from datetime import date

from sqlalchemy.orm import Session

from app.models.billing import Billing
from app.models.customer import Customer
from app.models.service_connection import ServiceConnection


def get_unpaid_bills_report(
    db: Session
):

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

    report = []

    total_unpaid = 0

    for row in results:

        amount = float(
            row.outstanding_balance
        )

        total_unpaid += amount

        report.append(
            {
                "bill_no": row.bill_no,
                "customer_name":
                    f"{row.first_name} {row.last_name}",
                "account_no": row.account_no,
                "due_date": row.due_date,
                "days_past_due":
                    (today - row.due_date).days,
                "outstanding_balance": amount
            }
        )

    return {
    "total_accounts": len(report),
    "total_unpaid": round(
        total_unpaid,
        2
    ),
    "details": report
}