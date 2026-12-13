from pydantic import BaseModel
from datetime import date


class ReconnectionBase(BaseModel):

    reconnection_no: str

    service_connection_id: int

    disconnection_id: int

    payment_id: int

    reconnection_fee: float

    reconnection_date: date

    status_code: str

    remarks: str | None = None


class ReconnectionCreate(
    ReconnectionBase
):
    pass


class ReconnectionResponse(
    ReconnectionBase
):

    reconnection_id: int

    class Config:
        from_attributes = True