from fastapi import APIRouter , Depends
from schemas import Review, Prediction
from model import models, get_model

router= APIRouter()

@router.post("/prediction",response_model=Prediction)
def prediction(review:Review, model:dict=Depends(get_model)):
    pos = sum(1 for w in review.text.lower().split() if w in models["positive"])
    neg = sum(1 for w in review.text.lower().split() if w in models["negative"])
    if pos>neg:
        return {"label":"postive","score":1.0}
    if pos<neg:
        return {"label":"negative","score":1.0}
    return {"label":"unknown","score":None}