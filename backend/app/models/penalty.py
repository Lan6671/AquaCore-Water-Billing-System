from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Penalty(Base):

    __tablename__ = "penalties"
    __table_args__ = {"schema": "billing"}

    penalty_id = Column(
        BigInteger,
        primary_key=True
    )

    billing_id = Column(
        BigInteger,
        nullable=False
    )

    billing_month = Column(
        Integer,
        nullable=False
    )

    billing_year = Column(
        Integer,
        nullable=False
    )

    base_amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    penalty_rate = Column(
        Numeric(12, 4),
        nullable=False
    )

    penalty_amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    generated_date = Column(
        Date,
        nullable=False
    )

    status_code = Column(
        String(20),
        nullable=False
    )

    remarks = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )