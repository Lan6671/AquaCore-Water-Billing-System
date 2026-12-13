from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.database.database import get_db



from app.services.reporting_service import (
    get_statement_of_account,
    get_customer_ledger,
    get_daily_collection_report,
    get_collection_summary,
    get_collection_details,
    get_collection_report_data
)

from app.services.pdf_service import generate_soa_pdf
from app.services.pdf_service_v2 import generate_soa_pdf_v2
from app.services.pdf_service_v2 import generate_collection_report_pdf
from app.services.water_bill_service import (
    get_water_bill
)

from app.services.pdf_service_v2 import (
    generate_water_bill_pdf
)
from app.services.aging_report_service import (
    get_aging_report
)
from app.services.unpaid_bills_report_service import (
    get_unpaid_bills_report
)



router = APIRouter(
    prefix="/reports",
    tags=["Reporting"]
)


@router.get("/soa/{service_connection_id}")
def statement_of_account(
    service_connection_id: int,
    db: Session = Depends(get_db)
):
    return get_statement_of_account(
        db,
        service_connection_id
    )


@router.get("/soa/{service_connection_id}/print")
def printable_statement_of_account(
    service_connection_id: int,
    db: Session = Depends(get_db)
):
    return get_printable_statement_of_account(
        db,
        service_connection_id
    )


@router.get("/soa/{service_connection_id}/pdf")
def generate_soa_pdf_endpoint(
    service_connection_id: int,
    db: Session = Depends(get_db)
):

    soa = get_statement_of_account(
        db,
        service_connection_id
    )

    pdf = generate_soa_pdf(soa)

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            f"attachment; filename=SOA-{service_connection_id}.pdf"
        }
    )

@router.get("/soa/{service_connection_id}/pdf-v2")
def generate_soa_pdf_v2_endpoint(
    service_connection_id: int,
    db: Session = Depends(get_db)
):

    soa = get_statement_of_account(
        db,
        service_connection_id
    )

    pdf = generate_soa_pdf_v2(soa)

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
                f"attachment; filename=SOA-V2-{service_connection_id}.pdf"
        }
    )
@router.get("/ledger/{service_connection_id}")
def customer_ledger(
    service_connection_id: int,
    date_from: str | None = None,
    date_to: str | None = None,
    db: Session = Depends(get_db)
):

    return get_customer_ledger(
        db,
        service_connection_id,
        date_from,
        date_to
    )
@router.get("/collections/daily")
def daily_collection_report(
    date: str | None = None,
    db: Session = Depends(get_db)
):
    return get_daily_collection_report(
        db,
        date
    )

@router.get("/collections/summary")
def collection_summary(
    date_from: str = None,
    date_to: str = None,
    db: Session = Depends(get_db)
):
    return get_collection_summary(
        db,
        date_from,
        date_to
    )

@router.get("/collections/details")
def collection_details(
    date_from: str = None,
    date_to: str = None,
    db: Session = Depends(get_db)
):
    return get_collection_details(
        db,
        date_from,
        date_to
    )

@router.get("/collections/pdf")
def collection_pdf_report(
    date_from: str = None,
    date_to: str = None,
    db: Session = Depends(get_db)
):

    report_data = get_collection_report_data(
        db,
        date_from,
        date_to
    )

    pdf = generate_collection_report_pdf(
        report_data
    )

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            "attachment; filename=collection_report.pdf"
        }
    )
@router.get("/water-bill/{billing_id}/pdf")
def water_bill_pdf(
    billing_id: int,
    db: Session = Depends(get_db)
):

    water_bill = get_water_bill(
        billing_id,
        db
    )

    pdf = generate_water_bill_pdf(
        water_bill
    )

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            f"attachment; filename=WaterBill-{billing_id}.pdf"
        }
    )
@router.get("/aging")
def aging_report(
    db: Session = Depends(get_db)
):
    return get_aging_report(
        db
    )
@router.get("/unpaid-bills")
def unpaid_bills_report(
    db: Session = Depends(get_db)
):
    return get_unpaid_bills_report(
        db
    )