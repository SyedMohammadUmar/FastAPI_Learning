from fastapi import FastAPI
import time
import asyncio

app= FastAPI()

@app.get("/slow-sync")
def slow_sync():
    time.sleep(5)
    return {"done":"sync"}

@app.get("/slow-async-blocking")
async def slow_async_blocking():
    time.sleep(5)
    return {"done":"async-blocking"}

@app.get("/slow-async-non-blocking")
async def slow_async_non_blocking():
    await asyncio.sleep(5)
    return {"done":"async-ok"}