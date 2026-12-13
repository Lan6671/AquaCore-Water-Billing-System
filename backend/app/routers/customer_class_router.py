from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.customer_class import CustomerClass
from app.schemas.customer_class_schema import CustomerClassCreate


router = APIRouter(
    prefix="/customer-classes",
    tags=["Customer Classes"]
)


@router.get("/")
def get_customer_classes(
    db: Session = Depends(get_db)
):
    return db.query(CustomerClass).all()


@router.get("/{customer_class_id}")
def get_customer_class(
    customer_class_id: int,
    db: Session = Depends(get_db)
):

    customer_class = db.query(CustomerClass).filter(
        CustomerClass.customer_class_id == customer_class_id
    ).first()

    if not customer_class:
        raise HTTPException(
            status_code=404,
            detail="Customer Class not found"
        )

    return customer_class


@router.post("/")
def create_customer_class(
    customer_class: CustomerClassCreate,
    db: Session = Depends(get_db)
):

    new_customer_class = CustomerClass(
        class_code=customer_class.class_code,
        class_name=customer_class.class_name,
        is_penalty_exempt=customer_class.is_penalty_exempt,
        is_discountable=customer_class.is_discountable
    )

    db.add(new_customer_class)

    db.commit()

    db.refresh(new_customer_class)

    return new_customer_class


@router.put("/{customer_class_id}")
def update_customer_class(
    customer_class_id: int,
    customer_class: CustomerClassCreate,
    db: Session = Depends(get_db)
):

    existing_customer_class = db.query(CustomerClass).filter(
        CustomerClass.customer_class_id == customer_class_id
    ).first()

    if not existing_customer_class:
        raise HTTPException(
            status_code=404,
            detail="Customer Class not found"
        )

    existing_customer_class.class_code = customer_class.class_code
    existing_customer_class.class_name = customer_class.class_name
    existing_customer_class.is_penalty_exempt = customer_class.is_penalty_exempt
    existing_customer_class.is_discountable = customer_class.is_discountable

    db.commit()

    db.refresh(existing_customer_class)

    return existing_customer_class


@router.delete("/{customer_class_id}")
def delete_customer_class(
    customer_class_id: int,
    db: Session = Depends(get_db)
):

    existing_customer_class = db.query(CustomerClass).filter(
        CustomerClass.customer_class_id == customer_class_id
    ).first()

    if not existing_customer_class:
        raise HTTPException(
            status_code=404,
            detail="Customer Class not found"
        )

    db.delete(existing_customer_class)

    db.commit()

    return {
        "message": "Customer Class deleted successfully"
    }