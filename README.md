# Employee Management API

A REST API for employee management built with FastAPI, with Pydantic validation and pytest unit tests. Implements [issue #1](https://github.com/sowjanyaallamsetty880-cloud/DavinAPIRepository/issues/1).

## Features

- Add an employee — `POST /employees`
- Retrieve employee details — `GET /employees/{id}` and `GET /employees`
- Update employee information — `PUT /employees/{id}`
- Delete an employee — `DELETE /employees/{id}`
- Request/response validation via Pydantic models
- Auto-generated API documentation (Swagger UI at `/docs`, ReDoc at `/redoc`)

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

```bash
.venv/bin/uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs for the interactive API documentation.

## Test

```bash
.venv/bin/python -m pytest -v
```

Test result: **17 passed**.
