import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException

load_dotenv()

app = FastAPI()

API_KEY= os.getenv("MY_KEY")
# if API_KEY is None:
#     raise RuntimeError("MY_KEY is not set")
if not API_KEY:
    raise RuntimeError("MY_KEY is not set")

@app.get("/secret")
def secret(x_api_key:str|None= Header(default=None)):
    if x_api_key!=API_KEY:
        raise HTTPException(status_code=401,detail="invalid API key")
    return {"msg":"access granted"}