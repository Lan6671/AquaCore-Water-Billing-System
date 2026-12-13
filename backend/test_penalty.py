from app.database.database import SessionLocal
from app.services.penalty_service import generate_penalties

db = SessionLocal()

try:
    result = generate_penalties(db)
    print(result)
finally:
    db.close()