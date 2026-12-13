from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import Text

from app.database.database import Base


class ReadingBatch(Base):

    __tablename__ = "reading_batches"
    __table_args__ = {"schema": "meter"}

    reading_batch_id = Column(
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

    billing_month = Column(
        Integer,
        nullable=False
    )

    billing_year = Column(
        Integer,
        nullable=False
    )

    reading_start_date = Column(
        Date,
        nullable=False
    )

    reading_end_date = Column(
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