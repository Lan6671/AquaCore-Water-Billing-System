from pydantic import BaseModel


class SitioBase(BaseModel):

    purok_id: int
    sitio_code: str
    sitio_name: str


class SitioCreate(SitioBase):
    pass


class SitioResponse(SitioBase):

    sitio_id: int

    class Config:
        from_attributes = True