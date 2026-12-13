from pydantic import BaseModel


class BillingDetailBase(BaseModel):

    billing_id: int

    line_no: int

    description: str

    consumption_from: float

    consumption_to: float

    quantity: float

    rate: float

    amount: float


class BillingDetailCreate(
    BillingDetailBase
):
    pass


class BillingDetailResponse(
    BillingDetailBase
):

    billing_detail_id: int

    class Config:
        from_attributes = True