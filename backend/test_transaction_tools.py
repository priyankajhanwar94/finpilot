from app.database.connection import SessionLocal
from app.services.transaction_tools import get_transactions

db = SessionLocal()

try:
    records = get_transactions(
        db=db,
        status="PENDING",
        min_amount=500000,
        limit=10
    )

    print("Records found:", len(records))

    for record in records:
        print(
            record.transaction_id,
            record.amount,
            record.status
        )

finally:
    db.close()