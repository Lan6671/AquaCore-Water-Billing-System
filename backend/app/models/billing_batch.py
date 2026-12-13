from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import Text
from sqlalchemy import DateTime

from app.database.database import Base


class BillingBatch(Base):

    __tablename__ = "billing_batches"
    __table_args__ = {"schema": "billing"}

    billing_batch_id = Column(
        BigInteger,
        primary_key=True
    )

    batch_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    zone_id = Column(
        BigInteger,
        nullable=False
    )

    reading_batch_id = Column(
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

    status_code = Column(
        String(20),
        nullable=False
    )

    generated_at = Column(
        DateTime
    )

    generated_by = Column(
        BigInteger
    )

    posted_at = Column(
        DateTime
    )

    posted_by = Column(
        BigInteger
    )

    remarks = Column(
        Text
    )