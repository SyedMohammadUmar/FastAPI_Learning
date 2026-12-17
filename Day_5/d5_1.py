from fastapi import FastAPI
from schemas import Review, Prediction
from model import models, clear_model, load_model
from contextlib import asynccontextmanager
from routes import router
@asynccontextmanager
async def lifespan(app:FastAPI()):
    load_model()
    yield
    clear_model()

app= FastAPI(lifespan=lifespan)

app.include_router(router)
