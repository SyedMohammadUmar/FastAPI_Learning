from fastapi.testclient import TestClient
from d2_sentiment import app

def test_positive_review():
    with TestClient(app) as client:
        response=client.post("/predict",json={"text":"I love this"})
        assert response.status_code==200
        assert response.json()["label"]=="positive"

def test_empty_text_review():
    with TestClient(app) as client:
        response=client.post("/predict",json={"text":""})
        assert response.status_code==400
        assert response.json()["detail"]=="empty review"

def test_whitespace_text_review():
    with TestClient(app) as client:
        response=client.post("/predict",json={"text":"   "})
        assert response.status_code==400
        assert response.json()["detail"]=="empty review"

def test_limit_greater_than_400_characters_review():
    with TestClient(app) as client:
        response=client.post("/predict",json={"text":"a"*400})
        assert response.status_code==200
        assert response.json()["label"]=="unknown"

def test_limit_less_than_400_characters_review():
    with TestClient(app) as client:
        response=client.post("/predict",json={"text":"a"*399})
        assert response.status_code==200
        assert response.json()["label"]=="unknown"