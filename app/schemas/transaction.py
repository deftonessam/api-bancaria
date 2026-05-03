from pydantic import BaseModel
from typing import Literal

class TransactionCreate(BaseModel):
    type: Literal["deposit", "withdraw"]
    amount: float

class TransactionResponse(BaseModel):
    id: int
    type: str
    amount: float

    class Config:
        from_attributes = True