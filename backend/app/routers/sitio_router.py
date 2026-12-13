from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.sitio import Sitio
from app.schemas.sitio_schema import SitioCreate

router = APIRouter(
    prefix="/sitios",
    tags=["Sitios"]
)


@router.get("/")
def get_sitios(
    db: Session = Depends(get_db)
):
    return db.query(Sitio).all()


@router.get("/{sitio_id}")
def get_sitio(
    sitio_id: int,
    db: Session = Depends(get_db)
):

    sitio = db.query(Sitio).filter(
        Sitio.sitio_id == sitio_id
    ).first()

    if not sitio:
        raise HTTPException(
            status_code=404,
            detail="Sitio not found"
        )

    return sitio


@router.post("/")
def create_sitio(
    sitio: SitioCreate,
    db: Session = Depends(get_db)
):

    new_sitio = Sitio(
        purok_id=sitio.purok_id,
        sitio_code=sitio.sitio_code,
        sitio_name=sitio.sitio_name
    )

    db.add(new_sitio)
    db.commit()
    db.refresh(new_sitio)

    return new_sitio


@router.put("/{sitio_id}")
def update_sitio(
    sitio_id: int,
    sitio: SitioCreate,
    db: Session = Depends(get_db)
):

    existing_sitio = db.query(Sitio).filter(
        Sitio.sitio_id == sitio_id
    ).first()

    if not existing_sitio:
        raise HTTPException(
            status_code=404,
            detail="Sitio not found"
        )

    existing_sitio.purok_id = sitio.purok_id
    existing_sitio.sitio_code = sitio.sitio_code
    existing_sitio.sitio_name = sitio.sitio_name

    db.commit()
    db.refresh(existing_sitio)

    return existing_sitio


@router.delete("/{sitio_id}")
def delete_sitio(
    sitio_id: int,
    db: Session = Depends(get_db)
):

    existing_sitio = db.query(Sitio).filter(
        Sitio.sitio_id == sitio_id
    ).first()

    if not existing_sitio:
        raise HTTPException(
            status_code=404,
            detail="Sitio not found"
        )

    db.delete(existing_sitio)
    db.commit()

    return {
        "message": "Sitio deleted successfully"
    }