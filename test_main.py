"""Unit tests for the Employee Management API."""

import pytest
from fastapi.testclient import TestClient

import main
from main import app, employees


@pytest.fixture(autouse=True)
def reset_store():
    employees.clear()
    main._next_id = 1
    yield


client = TestClient(app)

VALID_EMPLOYEE = {
    "name": "Jane Doe",
    "email": "jane.doe@example.com",
    "department": "Engineering",
    "salary": 75000.0,
}


def test_create_employee_returns_201_with_id():
    response = client.post("/employees", json=VALID_EMPLOYEE)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["name"] == "Jane Doe"
    assert body["email"] == "jane.doe@example.com"
    assert body["department"] == "Engineering"
    assert body["salary"] == 75000.0


def test_create_employee_assigns_incrementing_ids():
    first = client.post("/employees", json=VALID_EMPLOYEE).json()
    second = client.post("/employees", json=VALID_EMPLOYEE).json()
    assert first["id"] == 1
    assert second["id"] == 2


@pytest.mark.parametrize(
    "payload",
    [
        {**VALID_EMPLOYEE, "name": ""},
        {**VALID_EMPLOYEE, "email": "not-an-email"},
        {**VALID_EMPLOYEE, "department": ""},
        {**VALID_EMPLOYEE, "salary": 0},
        {**VALID_EMPLOYEE, "salary": -100},
        {"name": "Jane Doe"},  # missing required fields
    ],
)
def test_create_employee_rejects_invalid_payloads(payload):
    response = client.post("/employees", json=payload)
    assert response.status_code == 422


def test_list_employees_returns_all():
    client.post("/employees", json=VALID_EMPLOYEE)
    client.post("/employees", json={**VALID_EMPLOYEE, "name": "John Smith"})
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_employee_by_id():
    created = client.post("/employees", json=VALID_EMPLOYEE).json()
    response = client.get(f"/employees/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_employee_not_found():
    response = client.get("/employees/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"


def test_update_employee_partial():
    created = client.post("/employees", json=VALID_EMPLOYEE).json()
    response = client.put(f"/employees/{created['id']}", json={"salary": 90000.0})
    assert response.status_code == 200
    body = response.json()
    assert body["salary"] == 90000.0
    assert body["name"] == "Jane Doe"  # unchanged


def test_update_employee_validates_fields():
    created = client.post("/employees", json=VALID_EMPLOYEE).json()
    response = client.put(f"/employees/{created['id']}", json={"salary": -5})
    assert response.status_code == 422


def test_update_employee_not_found():
    response = client.put("/employees/999", json={"name": "Nobody"})
    assert response.status_code == 404


def test_delete_employee():
    created = client.post("/employees", json=VALID_EMPLOYEE).json()
    response = client.delete(f"/employees/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/employees/{created['id']}").status_code == 404


def test_delete_employee_not_found():
    response = client.delete("/employees/999")
    assert response.status_code == 404


def test_openapi_docs_available():
    assert client.get("/docs").status_code == 200
    schema = client.get("/openapi.json")
    assert schema.status_code == 200
    paths = schema.json()["paths"]
    for path in ("/employees", "/employees/{employee_id}"):
        assert path in paths
