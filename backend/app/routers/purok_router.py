from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.purok import Purok
from app.schemas.purok_schema import PurokCreate

router = APIRouter(
    prefix="/puroks",
    tags=["Puroks"]
)


@router.get("/")
def get_puroks(
    db: Session = Depends(get_db)
):
    return db.query(Purok).all()


@router.get("/{purok_id}")
def get_purok(
    purok_id: int,
    db: Session = Depends(get_db)
):

    purok = db.query(Purok).filter(
        Purok.purok_id == purok_id
    ).first()

    if not purok:
        raise HTTPException(
            status_code=404,
            detail="Purok not found"
        )

    return purok


@router.post("/")
def create_purok(
    purok: PurokCreate,
    db: Session = Depends(get_db)
):

    new_purok = Purok(
        barangay_id=purok.barangay_id,
        purok_code=purok.purok_code,
        purok_name=purok.purok_name
    )

    db.add(new_purok)
    db.commit()
    db.refresh(new_purok)

    return new_purok


@router.put("/{purok_id}")
def update_purok(
    purok_id: int,
    purok: PurokCreate,
    db: Session = Depends(get_db)
):

    existing_purok = db.query(Purok).filter(
        Purok.purok_id == purok_id
    ).first()

    if not existing_purok:
        raise HTTPException(
            status_code=404,
            detail="Purok not found"
        )

    existing_purok.barangay_id = purok.barangay_id
    existing_purok.purok_code = purok.purok_code
    existing_purok.purok_name = purok.purok_name

    db.commit()
    db.refresh(existing_purok)

    return existing_purok


@router.delete("/{purok_id}")
def delete_purok(
    purok_id: int,
    db: Session = Depends(get_db)
):

    existing_purok = db.query(Purok).filter(
        Purok.purok_id == purok_id
    ).first()

    if not existing_purok:
        raise HTTPException(
            status_code=404,
            detail="Purok not found"
        )

    db.delete(existing_purok)
    db.commit()

    return {
        "message": "Purok deleted successfully"
    }