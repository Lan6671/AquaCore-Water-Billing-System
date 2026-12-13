from pydantic import BaseModel

class RateDetailUpdate(BaseModel):
    rate_schedule_detail_id: int
    rate_per_cum: float


class RateScheduleUpdate(BaseModel):
    minimum_charge: float
    rate_details: list[RateDetailUpdate]