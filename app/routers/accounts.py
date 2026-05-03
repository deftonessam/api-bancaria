from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.account import Account
from app.models.transaction import Transaction
from app.models.user import User
from app.dependencies.auth import get_current_user


router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"]
)


@router.post("/")
async def create_account(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    account = Account(
        user_id=current_user.id,
        balance=0
    )

    db.add(account)

    await db.commit()

    await db.refresh(account)

    return {
        "message": "Conta criada com sucesso.",
        "account_id": account.id
    }


@router.get("/")
async def get_accounts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = await db.execute(
        select(Account).where(
            Account.user_id == current_user.id
        )
    )

    return result.scalars().all()


@router.get("/{account_id}/statement")
async def get_statement(
    account_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = await db.execute(
        select(Account).where(
            Account.id == account_id,
            Account.user_id == current_user.id
        )
    )

    account = result.scalar_one_or_none()

    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conta não encontrada."
        )

    transactions_result = await db.execute(
        select(Transaction).where(
            Transaction.account_id == account.id
        )
    )

    transactions = transactions_result.scalars().all()

    return {
        "account_id": account.id,
        "balance": account.balance,
        "transactions": transactions
    }