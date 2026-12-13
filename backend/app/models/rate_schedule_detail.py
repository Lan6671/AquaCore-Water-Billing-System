from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Numeric
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship


class RateScheduleDetail(Base):

    __tablename__ = "rate_schedule_details"
    __table_args__ = {"schema": "master"}

    rate_schedule_detail_id = Column(
        BigInteger,
        primary_key=True
    )

    rate_schedule_id = Column(
        BigInteger,
        ForeignKey(
            "master.rate_schedules.rate_schedule_id"
        ),
        nullable=False
    )

    rate_schedule = relationship(
        "RateSchedule",
        back_populates="rate_details"
    )

    block_from = Column(
        Numeric(12, 2),
        nullable=False
    )

    block_to = Column(
        Numeric(12, 2),
        nullable=False
    )

    rate_per_cum = Column(
        Numeric(12, 2),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )