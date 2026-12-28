"""
TOPIC 8: Testing (with Pytest)
This is the small app we will test.
Run normally:  uvicorn 08_app:app --reload
"""
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello"}


@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
