from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import Date
from sqlalchemy import Text

from app.database.database import Base


class ServiceConnection(Base):

    __tablename__ = "service_connections"
    __table_args__ = {"schema": "customer"}

    service_connection_id = Column(
        BigInteger,
        primary_key=True
    )

    customer_id = Column(
        BigInteger,
        nullable=False
    )

    account_no = Column(
        String(30),
        nullable=False,
        unique=True
    )

    customer_class_id = Column(
        BigInteger,
        nullable=False
    )

    meter_size_id = Column(
        BigInteger
    )

    status_id = Column(
        BigInteger
    )

    zone_id = Column(
        BigInteger,
        nullable=False
    )

    barangay_id = Column(
        BigInteger,
        nullable=False
    )

    purok_id = Column(
        BigInteger,
        nullable=False
    )

    sitio_id = Column(
        BigInteger
    )

    street_address = Column(
        String(255)
    )

    connection_date = Column(
        Date
    )

    installation_date = Column(
        Date
    )

    is_penalty_exempt = Column(
        Boolean,
        default=False
    )

    is_discount_eligible = Column(
        Boolean,
        default=False
    )

    is_bulk_account = Column(
        Boolean,
        default=False
    )

    remarks = Column(
        Text
    )

    is_active = Column(
        Boolean,
        default=True
    )