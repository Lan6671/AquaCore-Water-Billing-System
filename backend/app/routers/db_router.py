from fastapi import APIRouter
from sqlalchemy import text

from app.database.database import engine

router = APIRouter()

@router.get("/db-test")
def db_test():

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT CURRENT_DATABASE();")
        )

        db_name = result.scalar()

    return {
        "database": db_name,
        "status": "connected"
    }