from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.ledger_transaction import (
    LedgerTransaction
)

from app.schemas.ledger_transaction_schema import (
    LedgerTransactionCreate
)

router = APIRouter(
    prefix="/ledger-transactions",
    tags=["Ledger Transactions"]
)


@router.get("/")
def get_ledger_transactions(
    db: Session = Depends(get_db)
):
    return db.query(
        LedgerTransaction
    ).all()


@router.get("/customer-ledger/{service_connection_id}")
def get_customer_ledger(
    service_connection_id: int,
    db: Session = Depends(get_db)
):

    transactions = db.query(
        LedgerTransaction
    ).filter(
        LedgerTransaction.service_connection_id ==
        service_connection_id
    ).order_by(
        LedgerTransaction.transaction_date,
        LedgerTransaction.ledger_id
    ).all()

    if not transactions:
        raise HTTPException(
            status_code=404,
            detail="No ledger transactions found"
        )

    current_balance = (
        db.query(
            func.coalesce(
                func.sum(
                    LedgerTransaction.debit_amount
                ),
                0
            )
            -
            func.coalesce(
                func.sum(
                    LedgerTransaction.credit_amount
                ),
                0
            )
        ).filter(
            LedgerTransaction.service_connection_id ==
            service_connection_id
        ).scalar()
    )

    return {
        "service_connection_id":
            service_connection_id,

        "current_balance":
            current_balance,

        "transactions":
            transactions
    }


@router.get("/{ledger_id}")
def get_ledger_transaction(
    ledger_id: int,
    db: Session = Depends(get_db)
):

    ledger = db.query(
        LedgerTransaction
    ).filter(
        LedgerTransaction.ledger_id ==
        ledger_id
    ).first()

    if not ledger:
        raise HTTPException(
            status_code=404,
            detail="Ledger transaction not found"
        )

    return ledger


@router.post("/")
def create_ledger_transaction(
    ledger: LedgerTransactionCreate,
    db: Session = Depends(get_db)
):

    new_ledger = LedgerTransaction(
        **ledger.model_dump()
    )

    db.add(new_ledger)

    db.commit()

    db.refresh(new_ledger)

    return new_ledger


@router.put("/{ledger_id}")
def update_ledger_transaction(
    ledger_id: int,
    ledger: LedgerTransactionCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(
        LedgerTransaction
    ).filter(
        LedgerTransaction.ledger_id ==
        ledger_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Ledger transaction not found"
        )

    data = ledger.model_dump()

    for key, value in data.items():
        setattr(
            existing,
            key,
            value
        )

    db.commit()

    db.refresh(existing)

    return existing


@router.delete("/{ledger_id}")
def delete_ledger_transaction(
    ledger_id: int,
    db: Session = Depends(get_db)
):

    existing = db.query(
        LedgerTransaction
    ).filter(
        LedgerTransaction.ledger_id ==
        ledger_id
    ).first()

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Ledger transaction not found"
        )

    db.delete(existing)

    db.commit()

    return {
        "message":
            "Ledger transaction deleted successfully"
    }