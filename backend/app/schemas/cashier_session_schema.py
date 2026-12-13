from pydantic import BaseModel
from datetime import datetime


class CashierSessionBase(BaseModel):

    station_id: int

    cashier_id: int

    opening_time: datetime

    closing_time: datetime | None = None

    opening_amount: float = 0

    closing_amount: float = 0

    status_code: str

    remarks: str | None = None


class CashierSessionCreate(
    CashierSessionBase
):
    pass


class CashierSessionResponse(
    CashierSessionBase
):

    session_id: int

    class Config:
        from_attributes = True