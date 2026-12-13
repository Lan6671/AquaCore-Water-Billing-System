from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Boolean

from app.database.database import Base


class MeterSize(Base):

    __tablename__ = "meter_sizes"
    __table_args__ = {"schema": "master"}

    meter_size_id = Column(
        BigInteger,
        primary_key=True
    )

    size_code = Column(
        String(30),
        nullable=False
    )

    size_name = Column(
        String(50),
        nullable=False
    )

    diameter_mm = Column(
        Numeric(12, 2)
    )

    is_active = Column(
        Boolean,
        default=True
    )