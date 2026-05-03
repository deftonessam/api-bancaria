from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)

    type: Mapped[str]
    amount: Mapped[float]

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.id")
    )

    account = relationship("Account", back_populates="transactions")