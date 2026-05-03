from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True)

    balance: Mapped[float] = mapped_column(
        Numeric(10, 2),
        default=0
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    # relacionamento com usuário
    user = relationship(
        "User",
        back_populates="accounts"
    )

    # relacionamento com transações
    transactions = relationship(
        "Transaction",
        back_populates="account",
        cascade="all, delete-orphan"
    )