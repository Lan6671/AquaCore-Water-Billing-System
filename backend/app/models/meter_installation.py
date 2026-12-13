from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Boolean
from sqlalchemy import Date
from sqlalchemy import Numeric
from sqlalchemy import Text

from app.database.database import Base


class MeterInstallation(Base):

    __tablename__ = "meter_installations"
    __table_args__ = {"schema": "meter"}

    installation_id = Column(
        BigInteger,
        primary_key=True
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    meter_id = Column(
        BigInteger,
        nullable=False
    )

    installation_date = Column(
        Date
    )

    installation_reading = Column(
        Numeric(12, 2)
    )

    removal_date = Column(
        Date
    )

    removal_reading = Column(
        Numeric(12, 2)
    )

    is_current = Column(
        Boolean,
        default=True
    )

    remarks = Column(
        Text
    )