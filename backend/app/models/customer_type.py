from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean

from app.database.database import Base


class CustomerType(Base):

    __tablename__ = "customer_types"
    __table_args__ = {"schema": "master"}

    customer_type_id = Column(
        BigInteger,
        primary_key=True
    )

    customer_type_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    customer_type_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )