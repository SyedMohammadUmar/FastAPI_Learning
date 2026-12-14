from fastapi import FastAPI,HTTPException

app = FastAPI()

items = {1: "pen", 2: "book"}

@app.get("/store/{item_id}")
def get_item(item_id: int):
    if item_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid item ID")
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "name": items[item_id]}