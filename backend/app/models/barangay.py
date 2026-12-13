from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from app.database.database import Base


class Barangay(Base):

    __tablename__ = "barangays"
    __table_args__ = {"schema": "master"}

    barangay_id = Column(
        BigInteger,
        primary_key=True
    )

    zone_id = Column(
        BigInteger,
        ForeignKey("master.zones.zone_id")
    )

    barangay_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    barangay_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )