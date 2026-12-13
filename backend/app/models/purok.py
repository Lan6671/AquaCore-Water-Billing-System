from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from app.database.database import Base


class Purok(Base):

    __tablename__ = "puroks"
    __table_args__ = {"schema": "master"}

    purok_id = Column(
        BigInteger,
        primary_key=True
    )

    barangay_id = Column(
        BigInteger,
        ForeignKey("master.barangays.barangay_id"),
        nullable=False
    )

    purok_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    purok_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )