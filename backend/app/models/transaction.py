from app.database.base import Base
from sqlalchemy import Integer, String, Numeric, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from decimal import Decimal
from datetime import datetime, timezone
from sqlalchemy import ForeignKey


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    transaction_id: Mapped[str] = mapped_column(String(50),unique=True,nullable=False)
    account_id: Mapped[str] = mapped_column(String(50),nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(15,2),nullable=False)
    currency: Mapped[str] = mapped_column(String(3),default="INR")
    status: Mapped[str] = mapped_column(String(20),default="PENDING")
    payment_type: Mapped[str] = mapped_column(String(30),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)

    def __repr__(self) -> str:
        return f"Transaction(id={self.id!r}, transaction_id={self.transaction_id!r})"
