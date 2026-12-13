from pydantic import BaseModel


class BillingBatchBase(BaseModel):

    batch_no: str

    zone_id: int

    reading_batch_id: int

    billing_month: int
    billing_year: int

    status_code: str

    remarks: str | None = None


class BillingBatchCreate(
    BillingBatchBase
):
    pass


class BillingBatchResponse(
    BillingBatchBase
):

    billing_batch_id: int

    class Config:
        from_attributes = True