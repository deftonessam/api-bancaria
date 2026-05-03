from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.account import Account
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionType


class TransactionService:

    @staticmethod
    async def deposit(
        db: AsyncSession,
        account_id: int,
        amount: Decimal
    ):

        if amount <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O valor do depósito deve ser maior que zero."
            )

        result = await db.execute(
            select(Account).where(Account.id == account_id)
        )

        account = result.scalar_one_or_none()

        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conta não encontrada."
            )

        account.balance += amount

        transaction = Transaction(
            type=TransactionType.DEPOSIT,
            amount=amount,
            account_id=account.id
        )

        db.add(transaction)

        await db.commit()

        await db.refresh(account)

        return {
            "message": "Depósito realizado com sucesso.",
            "balance": account.balance
        }

    @staticmethod
    async def withdraw(
        db: AsyncSession,
        account_id: int,
        amount: Decimal
    ):

        if amount <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O valor do saque deve ser maior que zero."
            )

        result = await db.execute(
            select(Account).where(Account.id == account_id)
        )

        account = result.scalar_one_or_none()

        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conta não encontrada."
            )

        if account.balance < amount:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Saldo insuficiente."
            )

        account.balance -= amount

        transaction = Transaction(
            type=TransactionType.WITHDRAW,
            amount=amount,
            account_id=account.id
        )

        db.add(transaction)

        await db.commit()

        await db.refresh(account)

        return {
            "message": "Saque realizado com sucesso.",
            "balance": account.balance
        }