from pydantic import BaseModel
from datetime import date


class ReadingBatchBase(BaseModel):

    batch_no: str

    zone_id: int

    billing_month: int
    billing_year: int

    reading_start_date: date
    reading_end_date: date

    status_code: str

    remarks: str | None = None


class ReadingBatchCreate(
    ReadingBatchBase
):
    pass


class ReadingBatchResponse(
    ReadingBatchBase
):

    reading_batch_id: int

    class Config:
        from_attributes = True