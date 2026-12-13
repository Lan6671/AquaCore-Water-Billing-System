from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean

from app.database.database import Base


class Zone(Base):

    __tablename__ = "zones"
    __table_args__ = {"schema": "master"}

    zone_id = Column(
        BigInteger,
        primary_key=True
    )

    zone_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    zone_name = Column(
        String(100),
        nullable=False
    )

    reading_schedule_day = Column(
        Integer
    )

    reading_sequence = Column(
        Integer
    )

    billing_day = Column(
        Integer
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )