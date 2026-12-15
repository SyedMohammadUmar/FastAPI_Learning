from fastapi.testclient import TestClient
from d3_1 import app, get_model

def fake_get_model():
    return {"positive": {"wonderful"}, "negative": {"terrible"}}

def test_with_fake_model():
    app.dependency_overrides[get_model] = fake_get_model
    try:
        with TestClient(app) as client:
            r=client.post("/predict", json={"text": "Wonderful"})
            assert r.status_code==200
            assert r.json()["label"]=="positive"
    finally:
        app.dependency_overrides.clear()