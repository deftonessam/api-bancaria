from fastapi import APIRouter

from app.core.security import create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register")
async def register():

    return {
        "message": "usuário criado"
    }


@router.post("/login")
async def login():

    access_token = create_access_token(
        data={"sub": "usuario"}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }