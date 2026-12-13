from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from app.database.database import Base


class Sitio(Base):

    __tablename__ = "sitios"
    __table_args__ = {"schema": "master"}

    sitio_id = Column(
        BigInteger,
        primary_key=True
    )

    purok_id = Column(
        BigInteger,
        ForeignKey("master.puroks.purok_id"),
        nullable=False
    )

    sitio_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    sitio_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )