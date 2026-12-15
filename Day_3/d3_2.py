from fastapi import FastAPI, Depends
app= FastAPI()

def get_greetung():
    print("get_greeting ran")
    return "Hello"

@app.get("/a")
def route_a(greeting:str=Depends(get_greetung)):      # get_greetings ka result depend layega aur greeting variable mai store karega 
    return {"msg":greeting}

@app.get("/b")
def route_b(greeting:str=Depends(get_greetung)):
    return {"msg":greeting+" from route_b"}
