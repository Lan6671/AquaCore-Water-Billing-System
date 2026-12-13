from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import Numeric
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class LedgerTransaction(Base):

    __tablename__ = "ledger_transactions"
    __table_args__ = {
        "schema": "ledger"
    }

    ledger_id = Column(
        BigInteger,
        primary_key=True
    )

    service_connection_id = Column(
        BigInteger,
        nullable=False
    )

    transaction_date = Column(
        Date,
        nullable=False
    )

    reference_type = Column(
        String(50),
        nullable=False
    )

    reference_id = Column(
        BigInteger,
        nullable=False
    )

    description = Column(
        String(255)
    )

    billing_month = Column(
        Integer
    )

    billing_year = Column(
        Integer
    )

    debit_amount = Column(
        Numeric(12, 2),
        default=0
    )

    credit_amount = Column(
        Numeric(12, 2),
        default=0
    )

    remarks = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    created_by = Column(
        BigInteger
    )