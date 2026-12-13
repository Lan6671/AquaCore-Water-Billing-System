from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean

from app.database.database import Base


class CustomerClass(Base):

    __tablename__ = "customer_classes"
    __table_args__ = {"schema": "master"}

    customer_class_id = Column(
        BigInteger,
        primary_key=True
    )

    class_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    class_name = Column(
        String(100),
        nullable=False
    )

    is_penalty_exempt = Column(
        Boolean,
        nullable=False,
        default=False
    )

    is_discountable = Column(
        Boolean,
        nullable=False,
        default=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )