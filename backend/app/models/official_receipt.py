from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class OfficialReceipt(Base):

    __tablename__ = "official_receipts"
    __table_args__ = {"schema": "collection"}

    receipt_id = Column(
        BigInteger,
        primary_key=True
    )

    payment_id = Column(
        BigInteger,
        nullable=False
    )

    or_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    or_date = Column(
        Date,
        nullable=False
    )

    or_amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    printed_count = Column(
        Integer,
        default=0
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )