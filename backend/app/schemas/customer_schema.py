from pydantic import BaseModel


class CustomerBase(BaseModel):

    customer_no: str

    customer_type_id: int
    customer_class_id: int

    last_name: str
    first_name: str

    middle_name: str | None = None
    suffix_name: str | None = None

    contact_no: str | None = None
    email_address: str | None = None

    remarks: str | None = None

    status: str = "ACTIVE"


class CustomerCreate(CustomerBase):
    pass


class CustomerResponse(CustomerBase):

    customer_id: int

    class Config:
        from_attributes = True