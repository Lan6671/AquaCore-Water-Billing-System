from pydantic import BaseModel
from datetime import date


class MeterReadingBase(BaseModel):

    reading_batch_id: int
    service_connection_id: int
    meter_id: int

    reading_date: date

    previous_reading: float
    current_reading: float

    reading_source: str
    reading_status: str

    remarks: str | None = None

    gps_latitude: float | None = None
    gps_longitude: float | None = None

    photo_path: str | None = None


class MeterReadingCreate(
    MeterReadingBase
):
    pass


class MeterReadingResponse(
    MeterReadingBase
):

    reading_id: int
    consumption: float

    class Config:
        from_attributes = True