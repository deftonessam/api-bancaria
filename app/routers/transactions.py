from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/transactions")

@router.post("/deposit")
async def deposit():
    pass