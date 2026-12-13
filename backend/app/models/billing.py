from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Date
from sqlalchemy import Text

from app.database.database import Base


class Billing(Base):

    __tablename__ = "billings"
    __table_args__ = {"schema": "billing"}

    billing_id = Column(
        BigInteger,
        primary_key=True
    )

    billing_batch_id = Column(
        BigInteger,
        nullable=False
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    reading_id = Column(
        BigInteger,
        nullable=False
    )

    bill_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    billing_date = Column(
        Date,
        nullable=False
    )

    due_date = Column(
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

    minimum_charge = Column(
        Numeric(12, 2),
        default=0
    )

    water_charge = Column(
        Numeric(12, 2),
        default=0
    )

    penalty_amount = Column(
        Numeric(12, 2),
        default=0
    )

    adjustment_amount = Column(
        Numeric(12, 2),
        default=0
    )

    total_amount_due = Column(
        Numeric(12, 2),
        default=0
    )

    outstanding_balance = Column(
    Numeric(12, 2),
    default=0
    )
    status_code = Column(
        String(20)
    )

    remarks = Column(
        Text
    )