from pydantic import BaseModel
from datetime import date


class BillingBase(BaseModel):

    billing_batch_id: int
    service_connection_id: int
    reading_id: int

    bill_no: str

    billing_date: date
    due_date: date

    previous_reading: float
    current_reading: float
    consumption: float

    minimum_charge: float
    water_charge: float
    penalty_amount: float
    adjustment_amount: float

    status_code: str

    remarks: str | None = None


class BillingCreate(BillingBase):
    pass


class BillingResponse(BillingBase):

    billing_id: int
    total_amount_due: float

    class Config:
        from_attributes = True