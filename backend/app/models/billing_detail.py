from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class BillingDetail(Base):

    __tablename__ = "billing_details"
    __table_args__ = {"schema": "billing"}

    billing_detail_id = Column(
        BigInteger,
        primary_key=True
    )

    billing_id = Column(
        BigInteger,
        nullable=False
    )

    line_no = Column(
        Integer,
        nullable=False
    )

    description = Column(
        String(255),
        nullable=False
    )

    consumption_from = Column(
        Numeric(12, 2)
    )

    consumption_to = Column(
        Numeric(12, 2)
    )

    quantity = Column(
        Numeric(12, 2)
    )

    rate = Column(
        Numeric(12, 2)
    )

    amount = Column(
        Numeric(12, 2)
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )