from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    balance: Mapped[float] = mapped_column(default=0)

    transactions = relationship("Transaction", back_populates="account")