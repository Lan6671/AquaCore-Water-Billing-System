from pydantic import BaseModel
from datetime import date


class PenaltyBase(BaseModel):

    billing_id: int

    billing_month: int
    billing_year: int

    base_amount: float

    penalty_rate: float

    generated_date: date

    status_code: str

    remarks: str | None = None


class PenaltyCreate(
    PenaltyBase
):
    pass


class PenaltyResponse(
    PenaltyBase
):

    penalty_id: int

    penalty_amount: float

    class Config:
        from_attributes = True