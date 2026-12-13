from pydantic import BaseModel
from datetime import date


class MeterInstallationBase(BaseModel):

    service_connection_id: int

    meter_id: int

    installation_date: date

    installation_reading: float

    removal_date: date | None = None

    removal_reading: float | None = None

    is_current: bool = True

    remarks: str | None = None


class MeterInstallationCreate(
    MeterInstallationBase
):
    pass


class MeterInstallationResponse(
    MeterInstallationBase
):

    installation_id: int

    class Config:
        from_attributes = True