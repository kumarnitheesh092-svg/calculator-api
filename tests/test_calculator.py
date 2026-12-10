import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import calculator

client = TestClient(app)


# ---------- service layer ----------
def test_service_functions():
    assert calculator.add(2, 3) == 5
    assert calculator.subtract(5, 3) == 2
    assert calculator.multiply(4, 3) == 12
    assert calculator.divide(10, 4) == 2.5


def test_service_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculator.divide(1, 0)


# ---------- API: GET ----------
@pytest.mark.parametrize(
    "operation, expected",
    [("addition", 15), ("subtraction", 5), ("multiplication", 50), ("division", 2)],
)
def test_get(operation, expected):
    response = client.get(f"/api/v1/{operation}", params={"a": 10, "b": 5})
    assert response.status_code == 200
    assert response.json()["result"] == expected


# ---------- API: POST ----------
@pytest.mark.parametrize(
    "operation, expected",
    [("addition", 15), ("subtraction", 5), ("multiplication", 50), ("division", 2)],
)
def test_post(operation, expected):
    response = client.post(f"/api/v1/{operation}", json={"a": 10, "b": 5})
    assert response.status_code == 200
    assert response.json()["result"] == expected


# ---------- errors ----------
def test_division_by_zero_get():
    assert client.get("/api/v1/division", params={"a": 1, "b": 0}).status_code == 400


def test_division_by_zero_post():
    assert client.post("/api/v1/division", json={"a": 1, "b": 0}).status_code == 400


def test_invalid_input():
    assert client.post("/api/v1/addition", json={"a": "x", "b": 1}).status_code == 422
