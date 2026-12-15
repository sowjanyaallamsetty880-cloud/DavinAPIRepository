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

## Streamlit UI

A web UI for the API is included in `streamlit_app.py`. With the API running:

```bash
.venv/bin/streamlit run streamlit_app.py
```

Open http://localhost:8501 — it provides tabs to list, add, update, and delete employees. Set `API_URL` to point at a non-local API (default: `http://localhost:8000`).

## Test

```bash
.venv/bin/python -m pytest -v
```

Test result: **17 passed**.
