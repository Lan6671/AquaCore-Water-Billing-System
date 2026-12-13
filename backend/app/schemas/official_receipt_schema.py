from pydantic import BaseModel
from datetime import date


class OfficialReceiptBase(BaseModel):

    payment_id: int

    or_no: str

    or_date: date

    or_amount: float

    printed_count: int = 0


class OfficialReceiptCreate(
    OfficialReceiptBase
):
    pass


class OfficialReceiptResponse(
    OfficialReceiptBase
):

    receipt_id: int

    class Config:
        from_attributes = True