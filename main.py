"""Employee Management REST API built with FastAPI."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(
    title="Employee Management API",
    description="A REST API for managing employees with full CRUD support.",
    version="1.0.0",
)


class EmployeeBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Jane Doe"])
    email: EmailStr = Field(..., examples=["jane.doe@example.com"])
    department: str = Field(..., min_length=1, max_length=100, examples=["Engineering"])
    salary: float = Field(..., gt=0, examples=[75000.0])


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    department: str | None = Field(default=None, min_length=1, max_length=100)
    salary: float | None = Field(default=None, gt=0)


class Employee(EmployeeBase):
    id: int


employees: dict[int, Employee] = {}
_next_id = 1


@app.post("/employees", response_model=Employee, status_code=status.HTTP_201_CREATED, tags=["employees"])
def create_employee(employee: EmployeeCreate) -> Employee:
    """Add a new employee."""
    global _next_id
    record = Employee(id=_next_id, **employee.model_dump())
    employees[record.id] = record
    _next_id += 1
    return record


@app.get("/employees", response_model=list[Employee], tags=["employees"])
def list_employees() -> list[Employee]:
    """Retrieve all employees."""
    return list(employees.values())


@app.get("/employees/{employee_id}", response_model=Employee, tags=["employees"])
def get_employee(employee_id: int) -> Employee:
    """Retrieve a single employee by ID."""
    employee = employees.get(employee_id)
    if employee is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    return employee


@app.put("/employees/{employee_id}", response_model=Employee, tags=["employees"])
def update_employee(employee_id: int, update: EmployeeUpdate) -> Employee:
    """Update an existing employee's information."""
    employee = employees.get(employee_id)
    if employee is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    updated = employee.model_copy(update=update.model_dump(exclude_unset=True))
    employees[employee_id] = updated
    return updated


@app.delete("/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["employees"])
def delete_employee(employee_id: int) -> None:
    """Delete an employee."""
    if employee_id not in employees:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
    del employees[employee_id]
