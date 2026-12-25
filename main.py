from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(
    title="Day 18 - FastAPI",
    description="A simple FastAPI application demonstrating an API endpoint.",
    version="1.0.0",
)


class MessageRequest(BaseModel):
    name: str


@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI"}


@app.post("/greet")
def greet(request: MessageRequest):
    return {"message": f"Hello, {request.name}!"}
