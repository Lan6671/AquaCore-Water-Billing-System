from pydantic import BaseModel


class ZoneBase(BaseModel):

    zone_code: str
    zone_name: str
    reading_schedule_day: int
    reading_sequence: int
    billing_day: int


class ZoneCreate(ZoneBase):
    pass


class ZoneResponse(ZoneBase):

    zone_id: int

    class Config:
        from_attributes = True