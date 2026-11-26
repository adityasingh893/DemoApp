from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Calculator API" in response.json()["message"]


def test_add():
    response = client.get("/add", params={"a": 5, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 8


def test_subtract():
    response = client.get("/subtract", params={"a": 10, "b": 4})
    assert response.status_code == 200
    assert response.json()["result"] == 6


def test_multiply():
    response = client.get("/multiply", params={"a": 7, "b": 6})
    assert response.status_code == 200
    assert response.json()["result"] == 42


def test_divide():
    response = client.get("/divide", params={"a": 20, "b": 4})
    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_divide_by_zero():
    response = client.get("/divide", params={"a": 10, "b": 0})
    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot divide by zero"


def test_missing_param():
    response = client.get("/add", params={"a": 1})
    assert response.status_code == 422
