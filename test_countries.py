import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_countries_route_includes_spain():
    """
    Test that the /countries route returns a list of countries and includes 'Spain'.
    """
    response = client.get("/countries")
    assert response.status_code == 200
    countries = response.json()
    assert isinstance(countries, list)
    assert "Spain" in countries
