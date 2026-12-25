# Day 18 - FastAPI

This project is a simple FastAPI API created to demonstrate how quickly a modern Python web API can be built.

## Why use FastAPI?

- FastAPI is Python's modern framework for building APIs with high performance.
- Request and response data can be validated and documented automatically with Pydantic and OpenAPI.
- Type hints make endpoint code easier to read and maintain.
- It supports asynchronous endpoints for applications that need concurrent I/O.
- Interactive API documentation is available automatically at `/docs` and `/redoc`.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the API.

## Example

`GET /` returns:

```json
{"message": "Welcome to FastAPI"}
```
