import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base, get_db
from main import app

TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)

VALID_EXPENSE = {
    "amount": 25.50,
    "category": "Comida",
    "description": "Almuerzo",
    "date": "2024-06-01",
}


def test_create_expense():
    response = client.post("/expenses", json=VALID_EXPENSE)
    assert response.status_code == 201
    data = response.json()
    assert data["amount"] == 25.50
    assert data["category"] == "Comida"
    assert "id" in data


def test_create_expense_invalid_amount():
    bad = {**VALID_EXPENSE, "amount": -10}
    response = client.post("/expenses", json=bad)
    assert response.status_code == 422


def test_create_expense_zero_amount():
    bad = {**VALID_EXPENSE, "amount": 0}
    response = client.post("/expenses", json=bad)
    assert response.status_code == 422


def test_list_expenses_empty():
    response = client.get("/expenses")
    assert response.status_code == 200
    assert response.json() == []


def test_list_expenses():
    client.post("/expenses", json=VALID_EXPENSE)
    client.post("/expenses", json={**VALID_EXPENSE, "category": "Transporte", "amount": 10.0})
    response = client.get("/expenses")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_by_category():
    client.post("/expenses", json=VALID_EXPENSE)
    client.post("/expenses", json={**VALID_EXPENSE, "category": "Ocio", "amount": 50.0})
    response = client.get("/expenses?category=Comida")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["category"] == "Comida"


def test_filter_by_date_range():
    client.post("/expenses", json={**VALID_EXPENSE, "date": "2024-01-15"})
    client.post("/expenses", json={**VALID_EXPENSE, "date": "2024-06-15"})
    response = client.get("/expenses?date_from=2024-06-01&date_to=2024-06-30")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_delete_expense():
    created = client.post("/expenses", json=VALID_EXPENSE).json()
    response = client.delete(f"/expenses/{created['id']}")
    assert response.status_code == 204
    assert client.get("/expenses").json() == []


def test_delete_nonexistent_expense():
    response = client.delete("/expenses/999")
    assert response.status_code == 404


def test_update_expense():
    created = client.post("/expenses", json=VALID_EXPENSE).json()
    response = client.put(f"/expenses/{created['id']}", json={"amount": 99.99})
    assert response.status_code == 200
    assert response.json()["amount"] == 99.99
    assert response.json()["category"] == "Comida"


def test_update_nonexistent_expense():
    response = client.put("/expenses/999", json={"amount": 10.0})
    assert response.status_code == 404


def test_summary_empty():
    response = client.get("/expenses/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 0.0
    assert data["by_category"] == []


def test_summary_with_expenses():
    client.post("/expenses", json=VALID_EXPENSE)
    client.post("/expenses", json={**VALID_EXPENSE, "amount": 10.0})
    client.post("/expenses", json={**VALID_EXPENSE, "category": "Transporte", "amount": 20.0})
    response = client.get("/expenses/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 55.50
    categories = {item["category"]: item["total"] for item in data["by_category"]}
    assert categories["Comida"] == 35.50
    assert categories["Transporte"] == 20.0
