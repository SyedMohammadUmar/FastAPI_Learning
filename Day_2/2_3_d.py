from contextlib import asynccontextmanager
from fastapi import FastAPI

models={}

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("loading model...")
    models["tiny_model"]={"name":"tiny_model"}        # stand in for real model
    yield
    print("releasing model...")
    models.clear()

app= FastAPI(lifespan=lifespan)      # (A)top level

@app.get("/predict")
def predict():
    # model=load_model()            # (B)inside the end point
    return {"model_name":models["tiny_model"]["name"]}