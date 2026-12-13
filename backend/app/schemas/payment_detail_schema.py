from pydantic import BaseModel


class PaymentDetailBase(BaseModel):

    payment_id: int

    billing_id: int

    amount_applied: float


class PaymentDetailCreate(
    PaymentDetailBase
):
    pass


class PaymentDetailResponse(
    PaymentDetailBase
):

    payment_detail_id: int

    class Config:
        from_attributes = True