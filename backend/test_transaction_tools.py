from decimal import Decimal

from app.database.connection import SessionLocal
from app.services.transaction_tools import get_transaction_history, get_transactions,get_transaction_summary, investigate_delayed_payments

db = SessionLocal()

try:
    # records = get_transactions(
    #     db=db,
    #     status="PENDING",
    #     min_amount=500000,
    #     limit=10
    # )

    # records = get_transactions(db=db)
    # records = get_transaction_history(db, "ACC115")
    records = investigate_delayed_payments(
            db=db,
            min_amount=Decimal("500000"),
            hours_pending=48,
            limit=20
        )
    print(records)
    # print("Records found:", len(records))

    for record in records["transactions"]:
        print(
            record["transaction_id"],
            record["account_id"],
            record["amount"],
            record["payment_type"],
            record["created_at"],
            record["age_hours"]
        )

finally:
    db.close()