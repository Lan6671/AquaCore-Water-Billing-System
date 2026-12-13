from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Disconnection(Base):

    __tablename__ = "disconnections"
    __table_args__ = {"schema": "collection"}

    disconnection_id = Column(
        BigInteger,
        primary_key=True
    )

    disconnection_no = Column(
        String(50),
        nullable=False,
        unique=True
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    notice_date = Column(
        Date,
        nullable=False
    )

    scheduled_date = Column(
        Date,
        nullable=False
    )

    actual_date = Column(
        Date
    )

    reason = Column(
        String(255),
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