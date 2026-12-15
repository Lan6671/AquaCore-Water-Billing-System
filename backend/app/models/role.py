from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime


from app.database.database import Base


class Role(Base):

    __tablename__ = "roles"
    __table_args__ = {"schema": "security"}

    role_id = Column(
        BigInteger,
        primary_key=True
    )

    role_code = Column(
        String(30),
        nullable=False,
        unique=True
    )

    role_name = Column(
        String(100),
        nullable=False
    )

    is_active = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime
    )
    