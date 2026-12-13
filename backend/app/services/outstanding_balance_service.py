from decimal import Decimal
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.modules.billing.models.billing import Billing


class OutstandingBalanceService:

    @staticmethod
    def get_outstanding_balance(
        db: Session,
        service_connection_id: int
    ):
        """
        Computes current outstanding balance
        for a service connection.
        """

        billing_balance = (
            db.query(
                func.coalesce(
                    func.sum(Billing.outstanding_balance),
                    Decimal("0.00")
                )
            )
            .filter(
                Billing.service_connection_id == service_connection_id
            )
            .scalar()
        )

        total_balance = billing_balance

        if total_balance < 0:
            total_balance = Decimal("0.00")

        return {
            "service_connection_id": service_connection_id,
            "billing_balance": float(billing_balance),
            "total_balance": float(total_balance)
        }