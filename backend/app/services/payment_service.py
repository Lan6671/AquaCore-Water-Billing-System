from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.payment_detail import PaymentDetail
from app.models.billing import Billing
from app.models.penalty import Penalty
from app.models.ledger_transaction import (
    LedgerTransaction
)


def allocate_payment(
    payment_id: int,
    db: Session
):

    print("ALLOCATE PAYMENT FUNCTION RUNNING")

    payment = db.query(
        Payment
    ).filter(
        Payment.payment_id == payment_id
    ).first()

    if not payment:
        raise Exception(
            "Payment not found"
        )

    payment_details = db.query(
        PaymentDetail
    ).filter(
        PaymentDetail.payment_id == payment_id
    ).all()

    allocated_count = 0

    for detail in payment_details:

        billing = db.query(
            Billing
        ).filter(
            Billing.billing_id == detail.billing_id
        ).first()

        if not billing:
            continue

        amount_applied = float(
            detail.amount_applied
        )

        if billing.outstanding_balance is None:

            total_due = float(
                billing.total_amount_due
            )

        else:

            total_due = float(
                billing.outstanding_balance
            )

        outstanding_balance = (
            total_due - amount_applied
        )

        if outstanding_balance < 0:
            outstanding_balance = 0

        billing.outstanding_balance = (
            outstanding_balance
        )

        if outstanding_balance == 0:

            billing.status_code = (
                "PAID"
            )

            active_penalties = db.query(
                Penalty
            ).filter(
                Penalty.billing_id ==
                billing.billing_id,
                Penalty.status_code ==
                "ACTIVE"
            ).all()

            for penalty in active_penalties:

                penalty.status_code = (
                    "PAID"
                )

        else:

            billing.status_code = (
                "PARTIAL"
            )
    existing_ledger = db.query(
            LedgerTransaction
        ).filter(
            LedgerTransaction.reference_type == "PAYMENT",
            LedgerTransaction.reference_id == payment.payment_id
        ).first()

    if existing_ledger:
            return {
                "payment_id": payment.payment_id,
                "allocated_billings": allocated_count,
                "message": "Payment already allocated and posted to ledger"
            }       
    payment_ledger = LedgerTransaction(
    service_connection_id=
        payment.service_connection_id,

    transaction_date=
        payment.payment_date,

    reference_type=
        "PAYMENT",

    reference_id=
        payment.payment_id,

    description=
        f"Payment {payment.payment_no}",

    billing_month=
        payment.payment_date.month,

    billing_year=
        payment.payment_date.year,

    debit_amount=
        0,

    credit_amount=
        payment.amount_paid,

    remarks=
        "Auto-posted from Collection Engine",

    created_by=
        payment.cashier_id
    )

    db.add(payment_ledger)

    allocated_count += 1

    db.commit()

    return {
        "payment_id": payment_id,
        "allocated_billings": allocated_count
    }