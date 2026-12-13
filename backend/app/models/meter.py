from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Boolean
from sqlalchemy import Date
from sqlalchemy import Text

from app.database.database import Base


class Meter(Base):

    __tablename__ = "meters"
    __table_args__ = {"schema": "meter"}

    meter_id = Column(
        BigInteger,
        primary_key=True
    )

    meter_serial_no = Column(
        String(100),
        nullable=False,
        unique=True
    )

    meter_brand_id = Column(
        BigInteger,
        nullable=False
    )

    meter_size_id = Column(
        BigInteger,
        nullable=False
    )

    meter_status_id = Column(
        BigInteger,
        nullable=False
    )

    purchase_date = Column(
        Date
    )

    initial_reading = Column(
        Numeric(12, 2),
        default=0
    )

    remarks = Column(
        Text
    )

    is_active = Column(
        Boolean,
        default=True
    )