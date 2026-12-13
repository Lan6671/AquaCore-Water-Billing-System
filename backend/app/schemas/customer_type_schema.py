from pydantic import BaseModel


class CustomerTypeBase(BaseModel):

    customer_type_code: str
    customer_type_name: str


class CustomerTypeCreate(CustomerTypeBase):
    pass


class CustomerTypeResponse(CustomerTypeBase):

    customer_type_id: int

    class Config:
        from_attributes = True