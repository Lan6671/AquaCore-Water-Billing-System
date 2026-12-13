from pydantic import BaseModel


class BarangayBase(BaseModel):

    zone_id: int
    barangay_code: str
    barangay_name: str


class BarangayCreate(BarangayBase):
    pass


class BarangayResponse(BarangayBase):

    barangay_id: int

    class Config:
        from_attributes = True