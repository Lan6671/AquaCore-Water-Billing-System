from pydantic import BaseModel
from datetime import date


class CustomerCreditBase(BaseModel):

    customer_id: int

    amount: float

    credit_date: date

    reference_no: str | None = None

    remarks: str | None = None


class CustomerCreditCreate(
    CustomerCreditBase
):
    pass


class CustomerCreditResponse(
    CustomerCreditBase
):

    credit_id: int

    remaining_amount: float

    class Config:
        from_attributes = True