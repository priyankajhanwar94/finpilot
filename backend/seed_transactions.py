from app.database.connection import SessionLocal
from app.models.transaction import Transaction
from app.services.data_generator import generate_transactions

records = generate_transactions(1000)

session = SessionLocal()

try:
    session.add_all([
        Transaction(**record) for record in records
    ])

    session.commit()
    print(f"Successfully inserted {len(records)} transactions")

except Exception as error:
    session.rollback()
    print("Insertion failed:", error)

finally:
    session.close()