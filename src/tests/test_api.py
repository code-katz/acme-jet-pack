# Acme Jet Pack - API Integration Tests
# Tests define the expected flight-path API contract.
# Basic CRUD tests pass against the current placeholder API.
# Validation, 404, and fuel estimate tests require Session 1's enhancements.

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from api.routes import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)


# ---------------------------------------------------------------------------
# CRUD operations
# ---------------------------------------------------------------------------

def test_list_flight_paths():
    """GET /flight-paths/ returns 200 with a paths list."""
    response = client.get("/flight-paths/")
    assert response.status_code == 200
    data = response.json()
    assert "paths" in data
    assert isinstance(data["paths"], list)


def test_create_flight_path():
    """POST /flight-paths/ with valid data returns the created path."""
    payload = {"name": "Orbital Express", "altitude": 12000, "duration": 120}
    response = client.post("/flight-paths/", params=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Orbital Express"
    assert data["altitude"] == 12000
    assert data["duration"] == 120
    assert "id" in data


def test_get_flight_path():
    """GET /flight-paths/{id} returns 200 with the correct path id."""
    response = client.get("/flight-paths/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1


# ---------------------------------------------------------------------------
# 404 on missing path (requires Session 1 enhancements)
# ---------------------------------------------------------------------------

def test_get_flight_path_not_found():
    """GET /flight-paths/9999 returns 404 when the path does not exist."""
    response = client.get("/flight-paths/9999")
    assert response.status_code == 404


# ---------------------------------------------------------------------------
# Validation errors (requires Session 1 enhancements)
# ---------------------------------------------------------------------------

def test_create_flight_path_missing_name():
    """POST /flight-paths/ without a name returns 422."""
    payload = {"altitude": 5000, "duration": 60}
    response = client.post("/flight-paths/", params=payload)
    assert response.status_code == 422


def test_create_flight_path_negative_altitude():
    """POST /flight-paths/ with negative altitude returns 422."""
    payload = {"name": "Bad Path", "altitude": -100, "duration": 60}
    response = client.post("/flight-paths/", params=payload)
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# Fuel estimate calculation (requires Session 1 enhancements)
# ---------------------------------------------------------------------------

def test_fuel_estimate_calculation():
    """Fuel estimate endpoint returns a positive numeric estimate."""
    response = client.get(
        "/flight-paths/fuel-estimate",
        params={"altitude": 10000, "duration": 90},
    )
    assert response.status_code == 200
    data = response.json()
    assert "fuel_estimate" in data
    assert isinstance(data["fuel_estimate"], (int, float))
    assert data["fuel_estimate"] > 0
