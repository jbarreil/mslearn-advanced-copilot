from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert sorted(response.json()) == ["Seville"]


def test_cities_for_spain():
    response = client.get("/countries/Spain")
    assert response.status_code == 200

    cities = response.json()
    assert isinstance(cities, list)
    assert cities, "Se esperaba al menos una ciudad para Spain"
    assert all(isinstance(city, str) for city in cities)