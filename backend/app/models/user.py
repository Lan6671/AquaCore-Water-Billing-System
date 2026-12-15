from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime

from app.database.database import Base


class User(Base):

    __tablename__ = "users"
    __table_args__ = {"schema": "security"}

    user_id = Column(
        BigInteger,
        primary_key=True
    )

    username = Column(
        String(50),
        nullable=False,
        unique=True
    )

    password_hash = Column(
        String(255),
        nullable=False
    )

    first_name = Column(
        String(100),
        nullable=False
    )

    last_name = Column(
        String(100),
        nullable=False
    )

    role_id = Column(
        BigInteger,
        nullable=False
    )

    station_id = Column(
        BigInteger
    )

    is_active = Column(
        Boolean,
        default=True
    )

    last_login_at = Column(
        DateTime
    )

    created_at = Column(
        DateTime
    )
    