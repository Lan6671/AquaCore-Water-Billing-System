from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.customer import Customer
from app.schemas.customer_schema import CustomerCreate

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.get("/")
def get_customers(
    db: Session = Depends(get_db)
):
    return db.query(Customer).all()


@router.get("/{customer_id}")
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.post("/")
def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):

    new_customer = Customer(
        customer_no=customer.customer_no,
        customer_type_id=customer.customer_type_id,
        customer_class_id=customer.customer_class_id,

        last_name=customer.last_name,
        first_name=customer.first_name,
        middle_name=customer.middle_name,
        suffix_name=customer.suffix_name,

        contact_no=customer.contact_no,
        email_address=customer.email_address,

        remarks=customer.remarks,
        status=customer.status
    )

    db.add(new_customer)

    db.commit()

    db.refresh(new_customer)

    return new_customer


@router.put("/{customer_id}")
def update_customer(
    customer_id: int,
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):

    existing_customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not existing_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    existing_customer.customer_no = customer.customer_no

    existing_customer.customer_type_id = customer.customer_type_id
    existing_customer.customer_class_id = customer.customer_class_id

    existing_customer.last_name = customer.last_name
    existing_customer.first_name = customer.first_name
    existing_customer.middle_name = customer.middle_name
    existing_customer.suffix_name = customer.suffix_name

    existing_customer.contact_no = customer.contact_no
    existing_customer.email_address = customer.email_address

    existing_customer.remarks = customer.remarks
    existing_customer.status = customer.status

    db.commit()

    db.refresh(existing_customer)

    return existing_customer


@router.delete("/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    existing_customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not existing_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(existing_customer)

    db.commit()

    return {
        "message": "Customer deleted successfully"
    }