from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Text
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Reconnection(Base):

    __tablename__ = "reconnections"
    __table_args__ = {"schema": "collection"}

    reconnection_id = Column(
        BigInteger,
        primary_key=True
    )

    reconnection_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    disconnection_id = Column(
        BigInteger,
        nullable=False
    )

    payment_id = Column(
        BigInteger,
        nullable=False
    )

    reconnection_fee = Column(
        Numeric(12, 2),
        nullable=False
    )

    reconnection_date = Column(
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