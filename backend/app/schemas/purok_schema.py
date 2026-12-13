from pydantic import BaseModel


class PurokBase(BaseModel):

    barangay_id: int
    purok_code: str
    purok_name: str


class PurokCreate(PurokBase):
    pass


class PurokResponse(PurokBase):

    purok_id: int

    class Config:
        from_attributes = True