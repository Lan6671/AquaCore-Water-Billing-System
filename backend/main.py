from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.db_router import router as db_router
from app.routers.zone_router import router as zone_router
from app.routers.barangay_router import router as barangay_router
from app.routers.purok_router import router as purok_router
from app.routers.sitio_router import router as sitio_router
from app.routers.customer_class_router import router as customer_class_router
from app.routers.customer_type_router import router as customer_type_router
from app.routers.customer_router import router as customer_router
from app.routers.service_connection_router import (
    router as service_connection_router
)
from app.routers.meter_router import router as meter_router
from app.routers.meter_installation_router import (
    router as meter_installation_router
)
from app.routers.reading_batch_router import (
    router as reading_batch_router
)
from app.routers.meter_reading_router import (
    router as meter_reading_router
)
from app.routers.billing_batch_router import (
    router as billing_batch_router
)
from app.routers.billing_router import router as billing_router
from app.routers.billing_detail_router import (
    router as billing_detail_router
)
from app.routers.penalty_router import (
    router as penalty_router
)
from app.routers.cashier_session_router import (
    router as cashier_session_router
)
from app.routers.payment_router import (
    router as payment_router
)
from app.routers.payment_detail_router import (
    router as payment_detail_router
)
from app.routers.official_receipt_router import (
    router as official_receipt_router
)
from app.routers.customer_credit_router import (
    router as customer_credit_router
)
from app.routers.disconnection_router import (
    router as disconnection_router
)
from app.routers.reconnection_router import (
    router as reconnection_router
)
from app.routers.billing_engine_router import (
    router as billing_engine_router
)
from app.routers.ledger_transaction_router import router as ledger_transaction_router
from app.routers.reporting_router import router as reporting_router
from app.routers.dashboard import router as dashboard_router
from app.routers.rate_schedule_router import (
    router as rate_schedule_router
)
from app.routers.cashier_router import (
    router as cashier_router
)
from app.database.database import SessionLocal
from app.services.penalty_service import generate_penalties
from app.routers.auth_router import (
    router as auth_router
)

from fastapi import Depends
from app.security.api_security_guard import enforce_api_security

app = FastAPI(
    title="AquaCore Water Billing System",
    version="1.0.0",
    dependencies=[Depends(enforce_api_security)]
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://aqua-core-water-billing-system.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(cashier_router)
app.include_router(db_router)
app.include_router(zone_router)
app.include_router(barangay_router)
app.include_router(purok_router)
app.include_router(sitio_router)
app.include_router(customer_class_router)
app.include_router(customer_type_router)
app.include_router(customer_router)
app.include_router(service_connection_router)
app.include_router(meter_router)
app.include_router(
    meter_installation_router
)
app.include_router(
    reading_batch_router
)
app.include_router(
    meter_reading_router
)
app.include_router(
    billing_batch_router
)
app.include_router(billing_router)
app.include_router(
    billing_detail_router
)
app.include_router(
    penalty_router
)
app.include_router(
    cashier_session_router
)
app.include_router(payment_router)
app.include_router(
    payment_detail_router
)
app.include_router(
    official_receipt_router
)
app.include_router(
    customer_credit_router
)
app.include_router(
    disconnection_router
)
app.include_router(
    reconnection_router
)
app.include_router(
    billing_engine_router
)
app.include_router(
    ledger_transaction_router
)
app.include_router(reporting_router)
app.include_router(dashboard_router)
app.include_router(
    rate_schedule_router
)

@app.on_event("startup")
def startup_penalty_check():

    db = SessionLocal()

    try:
        result = generate_penalties(db)

        print(
            f"Penalty Engine Startup Check: "
            f"{result['generated_penalties']} penalties generated"
        )

    except Exception as ex:

        print(
            f"Penalty Engine Error: {str(ex)}"
        )

    finally:

        db.close()

@app.get("/")
def root():

    return {
        "system": "AquaCore",
        "status": "Running"
    }