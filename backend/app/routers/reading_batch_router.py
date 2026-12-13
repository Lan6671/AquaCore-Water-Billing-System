from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.models.reading_batch import ReadingBatch

from app.schemas.reading_batch_schema import (
    ReadingBatchCreate
)

router = APIRouter(
    prefix="/reading-batches",
    tags=["Reading Batches"]
)


@router.get("/")
def get_reading_batches(
    db: Session = Depends(get_db)
):
    return db.query(ReadingBatch).all()


@router.get("/{reading_batch_id}")
def get_reading_batch(
    reading_batch_id: int,
    db: Session = Depends(get_db)
):

    batch = db.query(
        ReadingBatch
    ).filter(
        ReadingBatch.reading_batch_id
        == reading_batch_id
    ).first()

    if not batch:
        raise HTTPException(
            status_code=404,
            detail="Reading Batch not found"
        )

    return batch


@router.post("/")
def create_reading_batch(
    batch: ReadingBatchCreate,
    db: Session = Depends(get_db)
):

    new_batch = ReadingBatch(
        **batch.model_dump()
    )

    db.add(new_batch)

    db.commit()

    db.refresh(new_batch)

    return new_batch


@router.put("/{reading_batch_id}")
def update_reading_batch(
    reading_batch_id: int,
    batch: ReadingBatchCreate,
    db: Session = Depends(get_db)
):

    existing_batch = db.query(
        ReadingBatch
    ).filter(
        ReadingBatch.reading_batch_id
        == reading_batch_id
    ).first()

    if not existing_batch:
        raise HTTPException(
            status_code=404,
            detail="Reading Batch not found"
        )

    data = batch.model_dump()

    for key, value in data.items():
        setattr(
            existing_batch,
            key,
            value
        )

    db.commit()

    db.refresh(existing_batch)

    return existing_batch


@router.delete("/{reading_batch_id}")
def delete_reading_batch(
    reading_batch_id: int,
    db: Session = Depends(get_db)
):

    existing_batch = db.query(
        ReadingBatch
    ).filter(
        ReadingBatch.reading_batch_id
        == reading_batch_id
    ).first()

    if not existing_batch:
        raise HTTPException(
            status_code=404,
            detail="Reading Batch not found"
        )

    db.delete(existing_batch)

    db.commit()

    return {
        "message":
        "Reading Batch deleted successfully"
    }