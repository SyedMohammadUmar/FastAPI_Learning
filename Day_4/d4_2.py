import asyncio
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel


app = FastAPI()

async def word_stream():
    for word in ["one","two","three","four"]:
        yield word +" "
        await asyncio.sleep(1)


@app.get("/stream")
async def stream():
    return StreamingResponse(word_stream(),media_type="test/plain")


@app.get("/no-stream")
async def no_stream():
    words = []
    for word in ["one", "two", "three", "four"]:
        words.append(word)
        await asyncio.sleep(1)
    return " ".join(words)

class Prompt(BaseModel):
    text: str

async def echo_stream(text: str):
    for word in text.split():
        yield word+" "
        await asyncio.sleep(0.5)

@app.post("/chat")
async def chat(prompt: Prompt):
    return StreamingResponse(echo_stream(prompt.text), media_type="text/plain")