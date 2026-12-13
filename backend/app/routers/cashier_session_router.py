from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.cashier_session import CashierSession

from app.schemas.cashier_session_schema import (
    CashierSessionCreate
)

router = APIRouter(
    prefix="/cashier-sessions",
    tags=["Cashier Sessions"]
)


@router.get("/")
def get_cashier_sessions(
    db: Session = Depends(get_db)
):
    return db.query(CashierSession).all()


@router.get("/{session_id}")
def get_cashier_session(
    session_id: int,
    db: Session = Depends(get_db)
):

    session_record = db.query(
        CashierSession
    ).filter(
        CashierSession.session_id == session_id
    ).first()

    if not session_record:
        raise HTTPException(
            status_code=404,
            detail="Cashier Session not found"
        )

    return session_record


@router.post("/")
def create_cashier_session(
    session_data: CashierSessionCreate,
    db: Session = Depends(get_db)
):

    new_session = CashierSession(
        **session_data.model_dump()
    )

    db.add(new_session)

    db.commit()

    db.refresh(new_session)

    return new_session


@router.put("/{session_id}")
def update_cashier_session(
    session_id: int,
    session_data: CashierSessionCreate,
    db: Session = Depends(get_db)
):

    existing_session = db.query(
        CashierSession
    ).filter(
        CashierSession.session_id == session_id
    ).first()

    if not existing_session:
        raise HTTPException(
            status_code=404,
            detail="Cashier Session not found"
        )

    data = session_data.model_dump()

    for key, value in data.items():
        setattr(
            existing_session,
            key,
            value
        )

    db.commit()

    db.refresh(existing_session)

    return existing_session


@router.delete("/{session_id}")
def delete_cashier_session(
    session_id: int,
    db: Session = Depends(get_db)
):

    existing_session = db.query(
        CashierSession
    ).filter(
        CashierSession.session_id == session_id
    ).first()

    if not existing_session:
        raise HTTPException(
            status_code=404,
            detail="Cashier Session not found"
        )

    db.delete(existing_session)

    db.commit()

    return {
        "message": "Cashier Session deleted successfully"
    }