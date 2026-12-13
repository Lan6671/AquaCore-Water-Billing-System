from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import Text

from app.database.database import Base


class Customer(Base):

    __tablename__ = "customers"
    __table_args__ = {"schema": "customer"}

    customer_id = Column(
        BigInteger,
        primary_key=True
    )

    customer_no = Column(
        String(30),
        nullable=False,
        unique=True
    )

    customer_type_id = Column(
        BigInteger,
        nullable=False
    )

    customer_class_id = Column(
        BigInteger,
        nullable=True
    )

    last_name = Column(
        String(100)
    )

    first_name = Column(
        String(100)
    )

    middle_name = Column(
        String(100)
    )

    suffix_name = Column(
        String(50)
    )

    contact_no = Column(
        String(50)
    )

    email_address = Column(
        String(150)
    )

    remarks = Column(
        Text
    )

    status = Column(
        String(20),
        default="ACTIVE"
    )

    is_active = Column(
        Boolean,
        default=True
    )