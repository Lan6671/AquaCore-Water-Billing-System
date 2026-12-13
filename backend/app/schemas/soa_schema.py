from datetime import date
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel


class SOACustomerInfo(BaseModel):
    customer_id: int
    customer_no: str
    account_no: str
    customer_name: str
    contact_no: Optional[str] = None
    address: Optional[str] = None


class SOAAccountSummary(BaseModel):
    total_billings: Decimal
    total_penalties: Decimal
    total_payments: Decimal
    current_balance: Decimal


class SOABillingLine(BaseModel):
    billing_id: int
    bill_no: str
    billing_date: date
    due_date: date
    total_amount_due: Decimal
    outstanding_balance: Decimal
    status_code: str


class SOAPenaltyLine(BaseModel):
    penalty_id: int
    billing_id: int
    generated_date: date
    penalty_amount: Decimal
    status_code: str


class SOAPaymentLine(BaseModel):
    payment_id: int
    payment_no: str
    payment_date: date
    amount_paid: Decimal
    status_code: str


class SOALedgerLine(BaseModel):
    ledger_id: int
    transaction_date: date
    reference_type: str
    reference_id: int
    debit_amount: Decimal
    credit_amount: Decimal
    running_balance: Decimal


class StatementOfAccountResponse(BaseModel):
    customer_info: SOACustomerInfo
    account_summary: SOAAccountSummary
    billings: List[SOABillingLine]
    penalties: List[SOAPenaltyLine]
    payments: List[SOAPaymentLine]
    ledger_entries: List[SOALedgerLine]