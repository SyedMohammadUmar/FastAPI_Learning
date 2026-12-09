from fastapi import FastAPI

app= FastAPI()

def load_model():
    print("loading model...")
    return {"name":"tiny_model"}        # stand in for real model

model=load_model()      # (A)top level

@app.get("/predict")
def predict():
    # model=load_model()            # (B)inside the end point
    return {"model_name":model["name"]}
