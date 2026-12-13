from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.customer_type import CustomerType
from app.schemas.customer_type_schema import CustomerTypeCreate


router = APIRouter(
    prefix="/customer-types",
    tags=["Customer Types"]
)


@router.get("/")
def get_customer_types(
    db: Session = Depends(get_db)
):
    return db.query(CustomerType).all()


@router.get("/{customer_type_id}")
def get_customer_type(
    customer_type_id: int,
    db: Session = Depends(get_db)
):

    customer_type = db.query(CustomerType).filter(
        CustomerType.customer_type_id == customer_type_id
    ).first()

    if not customer_type:
        raise HTTPException(
            status_code=404,
            detail="Customer Type not found"
        )

    return customer_type


@router.post("/")
def create_customer_type(
    customer_type: CustomerTypeCreate,
    db: Session = Depends(get_db)
):

    new_customer_type = CustomerType(
        customer_type_code=customer_type.customer_type_code,
        customer_type_name=customer_type.customer_type_name
    )

    db.add(new_customer_type)

    db.commit()

    db.refresh(new_customer_type)

    return new_customer_type


@router.put("/{customer_type_id}")
def update_customer_type(
    customer_type_id: int,
    customer_type: CustomerTypeCreate,
    db: Session = Depends(get_db)
):

    existing_customer_type = db.query(CustomerType).filter(
        CustomerType.customer_type_id == customer_type_id
    ).first()

    if not existing_customer_type:
        raise HTTPException(
            status_code=404,
            detail="Customer Type not found"
        )

    existing_customer_type.customer_type_code = customer_type.customer_type_code
    existing_customer_type.customer_type_name = customer_type.customer_type_name

    db.commit()

    db.refresh(existing_customer_type)

    return existing_customer_type


@router.delete("/{customer_type_id}")
def delete_customer_type(
    customer_type_id: int,
    db: Session = Depends(get_db)
):

    existing_customer_type = db.query(CustomerType).filter(
        CustomerType.customer_type_id == customer_type_id
    ).first()

    if not existing_customer_type:
        raise HTTPException(
            status_code=404,
            detail="Customer Type not found"
        )

    db.delete(existing_customer_type)

    db.commit()

    return {
        "message": "Customer Type deleted successfully"
    }