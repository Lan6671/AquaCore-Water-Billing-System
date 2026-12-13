from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Date
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Payment(Base):

    __tablename__ = "payments"
    __table_args__ = {"schema": "collection"}

    payment_id = Column(
        BigInteger,
        primary_key=True
    )

    payment_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    payment_date = Column(
        Date,
        nullable=False
    )

    customer_id = Column(
        BigInteger,
        nullable=False
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    payment_method_id = Column(
        BigInteger,
        nullable=False
    )

    station_id = Column(
        BigInteger,
        nullable=False
    )

    cashier_id = Column(
        BigInteger,
        nullable=False
    )

    amount_paid = Column(
        Numeric(12, 2),
        nullable=False
    )

    remarks = Column(
        Text
    )

    status_code = Column(
        String(20),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )