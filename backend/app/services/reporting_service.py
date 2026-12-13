from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.service_connection import ServiceConnection
from app.models.billing import Billing
from app.models.penalty import Penalty
from app.models.payment import Payment
from app.models.ledger_transaction import LedgerTransaction


def get_statement_of_account(
    db: Session,
    service_connection_id: int
):
    service_connection = (
        db.query(ServiceConnection)
        .filter(
            ServiceConnection.service_connection_id
            == service_connection_id
        )
        .first()
    )

    if not service_connection:
        return {
            "error": "Service connection not found"
        }

    customer = (
        db.query(Customer)
        .filter(
            Customer.customer_id
            == service_connection.customer_id
        )
        .first()
    )

    billings = (
        db.query(Billing)
        .filter(
            Billing.service_connection_id
            == service_connection_id
        )
        .order_by(
            Billing.billing_date.desc()
        )
        .all()
    )

    penalties = (
        db.query(Penalty)
        .join(
            Billing,
            Billing.billing_id
            == Penalty.billing_id
        )
        .filter(
            Billing.service_connection_id
            == service_connection_id
        )
        .order_by(
            Penalty.generated_date.desc()
        )
        .all()
    )

    payments = (
        db.query(Payment)
        .filter(
            Payment.service_connection_id
            == service_connection_id
        )
        .order_by(
            Payment.payment_date.desc()
        )
        .all()
    )

    ledger_entries = (
        db.query(LedgerTransaction)
        .filter(
            LedgerTransaction.service_connection_id
            == service_connection_id
        )
        .order_by(
            LedgerTransaction.transaction_date.asc(),
            LedgerTransaction.ledger_id.asc()
        )
        .all()
    )

    running_balance = 0
    ledger_history = []

    for entry in ledger_entries:

        debit = float(entry.debit_amount or 0)
        credit = float(entry.credit_amount or 0)

        running_balance += (
            debit - credit
        )

        ledger_history.append(
            {
                "ledger_id": entry.ledger_id,
                "transaction_date": entry.transaction_date,
                "reference_type": entry.reference_type,
                "reference_id": entry.reference_id,
                "description": entry.description,
                "debit_amount": debit,
                "credit_amount": credit,
                "running_balance": round(
                    running_balance,
                    2
                )
            }
        )

    total_billings = sum(
        float(b.total_amount_due or 0)
        for b in billings
    )

    total_penalties = sum(
        float(p.penalty_amount or 0)
        for p in penalties
    )

    total_payments = sum(
        float(p.amount_paid or 0)
        for p in payments
    )

    soa_data = {
        "service_connection_id":
            service_connection.service_connection_id,

        "account_no":
            service_connection.account_no,

        "customer_id":
            customer.customer_id,

        "customer_no":
            customer.customer_no,

        "customer_name":
            f"{customer.first_name} "
            f"{customer.middle_name or ''} "
            f"{customer.last_name}".strip(),

        "contact_no":
            customer.contact_no,

        "address":
            service_connection.street_address,

        "account_summary": {
            "total_billings": round(
                total_billings,
                2
            ),
            "total_penalties": round(
                total_penalties,
                2
            ),
            "total_payments": round(
                total_payments,
                2
            ),
            "current_balance": round(
                running_balance,
                2
            )
        },

        "billings": [
            {
                "billing_id": billing.billing_id,
                "bill_no": billing.bill_no,
                "billing_date": billing.billing_date,
                "total_amount_due": billing.total_amount_due,
                "outstanding_balance": billing.outstanding_balance,
                "status_code": billing.status_code
            }
            for billing in billings
        ],

        "penalties": [
            {
                "penalty_id": penalty.penalty_id,
                "billing_id": penalty.billing_id,
                "generated_date": penalty.generated_date,
                "penalty_amount": penalty.penalty_amount,
                "status_code": penalty.status_code
            }
            for penalty in penalties
        ],

        "payments": [
            {
                "payment_id": payment.payment_id,
                "payment_no": payment.payment_no,
                "payment_date": payment.payment_date,
                "amount_paid": payment.amount_paid,
                "status_code": payment.status_code
            }
            for payment in payments
        ],

        "ledger_entries": ledger_history,

        
    }

    return soa_data

def get_printable_statement_of_account(
    db: Session,
    service_connection_id: int
):
    soa = get_statement_of_account(
        db,
        service_connection_id
    )

    if "error" in soa:
        return soa

    summary = soa["account_summary"]

    lines = []

    lines.append("=" * 60)
    lines.append("STATEMENT OF ACCOUNT")
    lines.append("=" * 60)
    lines.append("")

    lines.append(
        f"Account No : {soa['account_no']}"
    )

    lines.append(
        f"Customer   : {soa['customer_name']}"
    )

    lines.append(
        f"Contact No : {soa['contact_no']}"
    )

    lines.append(
        f"Address    : {soa['address']}"
    )

    lines.append("")

    lines.append("ACCOUNT SUMMARY")
    lines.append("-" * 60)

    lines.append(
        f"Total Billings  : {summary['total_billings']:,.2f}"
    )

    lines.append(
        f"Total Payments  : {summary['total_payments']:,.2f}"
    )

    lines.append(
        f"Total Penalties : {summary['total_penalties']:,.2f}"
    )

    lines.append(
        f"Current Balance : {summary['current_balance']:,.2f}"
    )

    lines.append("")
    lines.append("BILLING HISTORY")
    lines.append("-" * 60)

    for billing in soa["billings"]:
        lines.append(
            f"{billing['bill_no']} | "
            f"{billing['billing_date']} | "
            f"{float(billing['total_amount_due']):,.2f} | "
            f"{billing['status_code']}"
        )

    lines.append("")
    lines.append("PAYMENT HISTORY")
    lines.append("-" * 60)

    for payment in soa["payments"]:
        lines.append(
            f"{payment['payment_no']} | "
            f"{payment['payment_date']} | "
            f"{float(payment['amount_paid']):,.2f} | "
            f"{payment['status_code']}"
        )

    lines.append("")
    lines.append("PENALTY HISTORY")
    lines.append("-" * 60)

    for penalty in soa["penalties"]:
        lines.append(
            f"Penalty #{penalty['penalty_id']} | "
            f"{penalty['generated_date']} | "
            f"{float(penalty['penalty_amount']):,.2f} | "
            f"{penalty['status_code']}"
        )

    lines.append("")
    lines.append("LEDGER HISTORY")
    lines.append("-" * 60)

    for ledger in soa["ledger_entries"]:
        lines.append(
            f"{ledger['transaction_date']} | "
            f"{ledger['reference_type']} | "
            f"DR:{float(ledger['debit_amount']):,.2f} | "
            f"CR:{float(ledger['credit_amount']):,.2f} | "
            f"BAL:{float(ledger['running_balance']):,.2f}"
        )

    lines.append("")
    lines.append("=" * 60)
    lines.append(
        f"CURRENT BALANCE : {summary['current_balance']:,.2f}"
    )
    lines.append("=" * 60)

    return {
        "soa_text": "\n".join(lines)
    }
def get_customer_ledger(
    db: Session,
    service_connection_id: int,
    date_from=None,
    date_to=None
):

    soa = get_statement_of_account(
        db,
        service_connection_id
    )

    if "error" in soa:
        return soa

    filtered_entries = soa["ledger_entries"]

    if date_from:

        filtered_entries = [
            entry
            for entry in filtered_entries
            if str(entry["transaction_date"]) >= str(date_from)
        ]

    if date_to:

        filtered_entries = [
            entry
            for entry in filtered_entries
            if str(entry["transaction_date"]) <= str(date_to)
        ]

    return {
        "service_connection_id":
            soa["service_connection_id"],

        "account_no":
            soa["account_no"],

        "customer_name":
            soa["customer_name"],

        "current_balance":
            soa["account_summary"]["current_balance"],

        "ledger_entries":
            filtered_entries
    }

def get_daily_collection_report(
    db: Session,
    collection_date=None
):

    payments = (
        db.query(Payment)
        .all()
    )

    if collection_date:

        payments = [
            payment
            for payment in payments
            if str(payment.payment_date)
            == str(collection_date)
        ]

    total_collections = sum(
        float(payment.amount_paid or 0)
        for payment in payments
    )

    return {
        "collection_date":
            collection_date,

        "transaction_count":
            len(payments),

        "total_collections":
            round(
                total_collections,
                2
            )
    }

def get_collection_summary(
    db: Session,
    date_from=None,
    date_to=None
):

    payments = (
        db.query(Payment)
        .all()
    )

    if date_from:

        payments = [
            payment
            for payment in payments
            if str(payment.payment_date)
            >= str(date_from)
        ]

    if date_to:

        payments = [
            payment
            for payment in payments
            if str(payment.payment_date)
            <= str(date_to)
        ]

    total_collections = sum(
        float(payment.amount_paid or 0)
        for payment in payments
    )

    transaction_count = len(payments)

    average_collection = (
        total_collections / transaction_count
        if transaction_count > 0
        else 0
    )

    return {
        "date_from": date_from,
        "date_to": date_to,
        "transaction_count": transaction_count,
        "total_collections": round(
            total_collections,
            2
        ),
        "average_collection": round(
            average_collection,
            2
        )
    }

def get_collection_details(
    db: Session,
    date_from=None,
    date_to=None
):

    payments = (
        db.query(Payment)
        .order_by(
            Payment.payment_date.desc()
        )
        .all()
    )

    if date_from:

        payments = [
            payment
            for payment in payments
            if str(payment.payment_date)
            >= str(date_from)
        ]

    if date_to:

        payments = [
            payment
            for payment in payments
            if str(payment.payment_date)
            <= str(date_to)
        ]

    return {
        "date_from": date_from,
        "date_to": date_to,
        "transaction_count": len(payments),
        "payments": [
            {
                "payment_id":
                    payment.payment_id,

                "payment_no":
                    payment.payment_no,

                "service_connection_id":
                    payment.service_connection_id,

                "payment_date":
                    payment.payment_date,

                "amount_paid":
                    float(
                        payment.amount_paid or 0
                    ),

                "status_code":
                    payment.status_code
            }
            for payment in payments
        ]
    }

def get_collection_report_data(
    db: Session,
    date_from=None,
    date_to=None
):

    details = get_collection_details(
        db,
        date_from,
        date_to
    )

    summary = get_collection_summary(
        db,
        date_from,
        date_to
    )

    return {
        "date_from": date_from,
        "date_to": date_to,
        "transaction_count":
            summary["transaction_count"],

        "total_collections":
            summary["total_collections"],

        "payments":
            details["payments"]
    }