from pydantic import BaseModel
from datetime import date


class ServiceConnectionBase(BaseModel):

    customer_id: int

    account_no: str

    customer_class_id: int

    meter_size_id: int | None = None
    status_id: int | None = None

    zone_id: int
    barangay_id: int
    purok_id: int

    sitio_id: int | None = None

    street_address: str | None = None

    connection_date: date | None = None
    installation_date: date | None = None

    is_penalty_exempt: bool = False
    is_discount_eligible: bool = False
    is_bulk_account: bool = False

    remarks: str | None = None


class ServiceConnectionCreate(ServiceConnectionBase):
    pass


class ServiceConnectionResponse(ServiceConnectionBase):

    service_connection_id: int

    class Config:
        from_attributes = True