from pydantic import BaseModel

class Review(BaseModel):
    text:str

class Prediction(BaseModel):
    label:str
    score:float|None