from app.database.connection import SessionLocal
from app.services.transaction_tools import get_transaction_history, get_transactions,get_transaction_summary

db = SessionLocal()

try:
    # records = get_transactions(
    #     db=db,
    #     status="PENDING",
    #     min_amount=500000,
    #     limit=10
    # )

    # records = get_transactions(db=db)
    records = get_transaction_history(db, "ACC115")
    # print("Records found:", len(records))

    for record in records:
        print(
            record.transaction_id,
            record.account_id,
            record.status,
            record.amount,
            record.created_at
        )

finally:
    db.close()