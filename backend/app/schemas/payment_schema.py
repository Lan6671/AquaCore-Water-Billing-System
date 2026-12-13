from pydantic import BaseModel
from datetime import date


class PaymentBase(BaseModel):

    payment_no: str

    payment_date: date

    customer_id: int

    service_connection_id: int

    payment_method_id: int

    station_id: int

    cashier_id: int

    amount_paid: float

    status_code: str

    remarks: str | None = None


class PaymentCreate(PaymentBase):
    pass


class PaymentResponse(PaymentBase):

    payment_id: int

    class Config:
        from_attributes = True