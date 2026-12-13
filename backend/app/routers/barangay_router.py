from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.barangay import Barangay
from app.schemas.barangay_schema import BarangayCreate

router = APIRouter(
    prefix="/barangays",
    tags=["Barangays"]
)


@router.get("/")
def get_barangays(
    db: Session = Depends(get_db)
):
    return db.query(Barangay).all()


@router.get("/{barangay_id}")
def get_barangay(
    barangay_id: int,
    db: Session = Depends(get_db)
):

    barangay = db.query(Barangay).filter(
        Barangay.barangay_id == barangay_id
    ).first()

    if not barangay:
        raise HTTPException(
            status_code=404,
            detail="Barangay not found"
        )

    return barangay


@router.post("/")
def create_barangay(
    barangay: BarangayCreate,
    db: Session = Depends(get_db)
):

    new_barangay = Barangay(
        zone_id=barangay.zone_id,
        barangay_code=barangay.barangay_code,
        barangay_name=barangay.barangay_name
    )

    db.add(new_barangay)

    db.commit()

    db.refresh(new_barangay)

    return new_barangay


@router.put("/{barangay_id}")
def update_barangay(
    barangay_id: int,
    barangay: BarangayCreate,
    db: Session = Depends(get_db)
):

    existing_barangay = db.query(Barangay).filter(
        Barangay.barangay_id == barangay_id
    ).first()

    if not existing_barangay:
        raise HTTPException(
            status_code=404,
            detail="Barangay not found"
        )

    existing_barangay.zone_id = barangay.zone_id
    existing_barangay.barangay_code = barangay.barangay_code
    existing_barangay.barangay_name = barangay.barangay_name

    db.commit()

    db.refresh(existing_barangay)

    return existing_barangay


@router.delete("/{barangay_id}")
def delete_barangay(
    barangay_id: int,
    db: Session = Depends(get_db)
):

    existing_barangay = db.query(Barangay).filter(
        Barangay.barangay_id == barangay_id
    ).first()

    if not existing_barangay:
        raise HTTPException(
            status_code=404,
            detail="Barangay not found"
        )

    db.delete(existing_barangay)

    db.commit()

    return {
        "message": "Barangay deleted successfully"
    }