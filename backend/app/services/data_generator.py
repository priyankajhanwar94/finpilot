from decimal import Decimal
from datetime import datetime, timedelta, timezone
import random

def generate_transactions(count: int):
    txns = []
    statusType = ["PENDING", "SUCCESS", "FAILED"]
    paymentType = ["NEFT", "IMPS", "RTGS", "SWIFT"]

    conditionalRecords = int(count * 0.15)

    while count > 0:

        if conditionalRecords > 0:
            txn = {
                "transaction_id": f"TXN{count}",
                "account_id": f"ACC{random.randint(101, 150)}",
                "amount": Decimal(random.randint(500001, 2000000)),
                "currency": "INR",
                "status": "PENDING",
                "payment_type": random.choice(paymentType),
                "created_at": datetime.now(timezone.utc) - timedelta(
                    days=random.randint(3, 30),
                    hours=random.randint(0, 23)
                )
            }
            conditionalRecords -= 1

        else:
            txn = {
                "transaction_id": f"TXN{count}",
                "account_id": f"ACC{random.randint(101, 150)}",
                "amount": Decimal(random.randint(1000, 2000000)),
                "currency": "INR",
                "status": random.choice(statusType),
                "payment_type": random.choice(paymentType),
                "created_at": datetime.now(timezone.utc) - timedelta(
                    days=random.randint(0, 30),
                    hours=random.randint(0, 23)
                )
            }

        txns.append(txn)
        count -= 1

    return txns

