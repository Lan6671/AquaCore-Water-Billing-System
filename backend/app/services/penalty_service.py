from datetime import date
from datetime import timedelta

from sqlalchemy.orm import Session

from app.models.billing import Billing
from app.models.penalty import Penalty
from app.models.ledger_transaction import (
    LedgerTransaction
)


PENALTY_RATE = 0.05


def generate_penalties(
    db: Session
):

    overdue_billings = db.query(
        Billing
    ).filter(
        Billing.status_code == "OPEN",
        Billing.due_date < date.today()
    ).all()
    print(
        f"Found {len(overdue_billings)} overdue billings"
    )

    generated_count = 0

    for billing in overdue_billings:

        existing_penalty = db.query(
            Penalty
        ).filter(
            Penalty.billing_id ==
            billing.billing_id
        ).first()

        if existing_penalty:
            continue

        base_amount = float(
            billing.outstanding_balance
        )

        if base_amount <= 0:
            continue

        penalty_amount = round(
            base_amount * PENALTY_RATE,
            2
        )

        penalty = Penalty(
            billing_id=
                billing.billing_id,

            billing_month=
                billing.billing_date.month,

            billing_year=
                billing.billing_date.year,

            base_amount=
                base_amount,

            penalty_rate=
                PENALTY_RATE * 100,

            penalty_amount=
                penalty_amount,

            generated_date=
                date.today(),

            status_code=
                "ACTIVE",

            remarks=
                "Auto generated penalty"
        )

        db.add(
            penalty
        )

        db.flush()

        penalty_ledger = LedgerTransaction(
            service_connection_id=
                billing.service_connection_id,

            transaction_date=
                date.today(),

            reference_type=
                "PENALTY",

            reference_id=
                penalty.penalty_id,

            description=
                f"Penalty for Billing {billing.bill_no}",

            billing_month=
                billing.billing_date.month,

            billing_year=
                billing.billing_date.year,

            debit_amount=
                penalty_amount,

            credit_amount=
                0,

            remarks=
                "Auto-posted from Penalty Engine",

            created_by=
                1
        )

        db.add(
            penalty_ledger
        )

        billing.penalty_amount = (
            penalty_amount
        )

        billing.total_amount_due = (
            float(billing.minimum_charge)
            + float(billing.water_charge)
            + float(billing.penalty_amount)
            + float(billing.adjustment_amount)
        )

        generated_count += 1

    db.commit()

    return {
        "generated_penalties":
            generated_count
    }