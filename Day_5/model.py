from fastapi import HTTPException

models={}
def load_model():
    models["positive"]={"love","great","good"}
    models["negative"]={"bad","hate","awful"}

def clear_model():
    models.clear()

def get_model():
    if "positive" not in models:
        raise HTTPException(status_code=503, detail="model not loaded")
    return models

