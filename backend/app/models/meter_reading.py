from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Date
from sqlalchemy import Text

from app.database.database import Base


class MeterReading(Base):

    __tablename__ = "meter_readings"
    __table_args__ = {"schema": "meter"}

    reading_id = Column(
        BigInteger,
        primary_key=True
    )

    reading_batch_id = Column(
        BigInteger,
        nullable=False
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    meter_id = Column(
        BigInteger,
        nullable=False
    )

    reading_date = Column(
        Date,
        nullable=False
    )

    previous_reading = Column(
        Numeric(12, 2),
        nullable=False
    )

    current_reading = Column(
        Numeric(12, 2),
        nullable=False
    )

    consumption = Column(
        Numeric(12, 2),
        nullable=False
    )

    reading_source = Column(
        String(30)
    )

    reading_status = Column(
        String(30)
    )

    remarks = Column(
        Text
    )

    gps_latitude = Column(
        Numeric(12, 8)
    )

    gps_longitude = Column(
        Numeric(12, 8)
    )

    photo_path = Column(
        String(255)
    )