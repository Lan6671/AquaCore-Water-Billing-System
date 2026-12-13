from pydantic import BaseModel
from datetime import date
from decimal import Decimal


class LedgerTransactionCreate(BaseModel):

    service_connection_id: int

    transaction_date: date

    reference_type: str

    reference_id: int

    description: str | None = None

    billing_month: int | None = None

    billing_year: int | None = None

    debit_amount: Decimal = 0

    credit_amount: Decimal = 0

    remarks: str | None = None

    created_by: int | None = None


class LedgerTransactionResponse(
    LedgerTransactionCreate
):

    ledger_id: int

    class Config:
        from_attributes = True