from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel
from contextlib import asynccontextmanager
import string
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Review(BaseModel):
    text:str

class Prediction(BaseModel):
    label:str
    score:float|None

models={}

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("loading model...")
    models["positive"]={"love","great","good"}
    models["negative"]={"hate","bad","awful"}

    yield
    logger.info("releasing model...")
    models.clear()

app= FastAPI(lifespan=lifespan)

def get_model():
    if "positive" not in models:
        raise HTTPException(status_code=503, detail="model not loaded")
    return models

@app.post("/predict",response_model=Prediction)

def predict(review:Review, model:dict=Depends(get_model)):
    if len(review.text.strip())==0:
        logger.warning("rejected empty review")
        raise HTTPException(status_code=400, detail="empty review")
    if len(review.text)>400:
        raise HTTPException(status_code=400, detail="review too long")
    words = review.text.lower().split()
    pos,neg=0,0
    for w in words:
        w=w.strip(string.punctuation)
        if w in model["positive"]:
            pos+=1
        if w in model["negative"]:
            neg+=1
    if pos>neg:
        label="positive"
    elif pos<neg:
        label="negative"
    elif pos==neg!=0:
        label="neutral"
    else:
        label="unknown"
    if pos+neg!=0:
        score = max(pos,neg)/(pos+neg)
    else:
        score = None
    return {"label":label,"score":score,"words":words}

