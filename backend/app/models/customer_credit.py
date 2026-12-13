from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class CustomerCredit(Base):

    __tablename__ = "customer_credits"
    __table_args__ = {"schema": "collection"}

    credit_id = Column(
        BigInteger,
        primary_key=True
    )

    customer_id = Column(
        BigInteger,
        nullable=False
    )

    amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    remaining_amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    credit_date = Column(
        Date,
        nullable=False
    )

    reference_no = Column(
        String(50)
    )

    remarks = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )
