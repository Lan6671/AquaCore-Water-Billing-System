from pydantic import BaseModel


class CustomerClassBase(BaseModel):

    class_code: str
    class_name: str
    is_penalty_exempt: bool
    is_discountable: bool


class CustomerClassCreate(CustomerClassBase):
    pass


class CustomerClassResponse(CustomerClassBase):

    customer_class_id: int

    class Config:
        from_attributes = True