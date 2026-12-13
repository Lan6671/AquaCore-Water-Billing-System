from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class CashierSession(Base):

    __tablename__ = "cashier_sessions"
    __table_args__ = {"schema": "collection"}

    session_id = Column(
        BigInteger,
        primary_key=True
    )

    station_id = Column(
        BigInteger,
        nullable=False
    )

    cashier_id = Column(
        BigInteger,
        nullable=False
    )

    opening_time = Column(
        DateTime,
        nullable=False
    )

    closing_time = Column(
        DateTime
    )

    opening_amount = Column(
        Numeric(12, 2),
        default=0
    )

    closing_amount = Column(
        Numeric(12, 2),
        default=0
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