from contextlib import asynccontextmanager
from fastapi import FastAPI

from database import init_db
from routes.product import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)