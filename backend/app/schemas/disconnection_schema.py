from pydantic import BaseModel
from datetime import date


class DisconnectionBase(BaseModel):

    disconnection_no: str

    service_connection_id: int

    notice_date: date

    scheduled_date: date

    actual_date: date | None = None

    reason: str

    status_code: str

    remarks: str | None = None


class DisconnectionCreate(
    DisconnectionBase
):
    pass


class DisconnectionResponse(
    DisconnectionBase
):

    disconnection_id: int

    class Config:
        from_attributes = True