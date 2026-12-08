from fastapi import FastAPI
app=FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id:int,active:bool=False):
    return {"user_id":user_id,"active":active}
@app.get("/items/{item_id}")
def get_item(item_id:int,limit:int=10,q:str|None=None):
    return {"item_id":item_id,"limit":limit,"q":q}



    
from pydantic import BaseModel
class Prompt(BaseModel):
    text:str
    max_tokens:int=100
@app.post("/generate")
def generate(prompt:Prompt):
    return {"text":prompt.text,"max_tokens":prompt.max_tokens}