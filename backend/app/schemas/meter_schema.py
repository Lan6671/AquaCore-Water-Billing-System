from pydantic import BaseModel
from datetime import date


class MeterBase(BaseModel):

    meter_serial_no: str

    meter_brand_id: int
    meter_size_id: int
    meter_status_id: int

    purchase_date: date | None = None

    initial_reading: float = 0

    remarks: str | None = None


class MeterCreate(MeterBase):
    pass


class MeterResponse(MeterBase):

    meter_id: int

    class Config:
        from_attributes = True