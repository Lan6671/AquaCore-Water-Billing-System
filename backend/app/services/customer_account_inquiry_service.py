from sqlalchemy.orm import Session

from app.services.outstanding_balance_service import (
    OutstandingBalanceService
)


class CustomerAccountInquiryService:

    @staticmethod
    def get_account_summary(
        db: Session,
        service_connection_id: int
    ):

        balance_info = (
            OutstandingBalanceService.get_outstanding_balance(
                db=db,
                service_connection_id=service_connection_id
            )
        )

        return {
            "service_connection_id": service_connection_id,
            "account_status": "ACTIVE",
            "outstanding_balance": balance_info.get(
                "total_balance",
                0
            )
        }