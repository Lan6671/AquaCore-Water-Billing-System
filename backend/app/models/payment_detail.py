from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Numeric
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class PaymentDetail(Base):

    __tablename__ = "payment_details"
    __table_args__ = {"schema": "collection"}

    payment_detail_id = Column(
        BigInteger,
        primary_key=True
    )

    payment_id = Column(
        BigInteger,
        nullable=False
    )

    billing_id = Column(
        BigInteger,
        nullable=False
    )

    amount_applied = Column(
        Numeric(12, 2),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )