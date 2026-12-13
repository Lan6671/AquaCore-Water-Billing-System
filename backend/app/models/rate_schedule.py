from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Numeric
from sqlalchemy import Date
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base
from sqlalchemy.orm import relationship


class RateSchedule(Base):

    __tablename__ = "rate_schedules"
    __table_args__ = {"schema": "master"}
    
    rate_schedule_id = Column(
        BigInteger,
        primary_key=True
    )
    rate_details = relationship(
        "RateScheduleDetail",
        back_populates="rate_schedule",
        cascade="all, delete-orphan"
    )

    customer_class_id = Column(
        BigInteger,
        nullable=False
    )

    meter_size_id = Column(
        BigInteger,
        nullable=False
    )

    minimum_charge = Column(
        Numeric(12, 2),
        nullable=False
    )

    effective_date = Column(
        Date,
        nullable=False
    )

    end_date = Column(
        Date
    )

    is_active = Column(
        Boolean,
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    created_by = Column(
        BigInteger
    )

    updated_at = Column(
        DateTime
    )

    updated_by = Column(
        BigInteger
    )