from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.database import engine, Base
from app.routers.auth import router as auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield


app = FastAPI(
    title="Bank API",
    description="API bancária",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(auth_router)


@app.get("/")
async def root():

    return {
        "message": "API on"
    }

@app.get("/private")
async def private():
    return {"message": "privado"}