"""
The test file. Pytest finds files/functions starting with 'test_'.
Run:  pytest 08_test_app.py -v

TestClient lets us call the API without starting a real server.
"""
from fastapi.testclient import TestClient
import importlib

# import the app from 08_app.py (filename starts with a number)
app_module = importlib.import_module("08_app")
client = TestClient(app_module.app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello"}


def test_add():
    response = client.get("/add?a=2&b=3")
    assert response.status_code == 200
    assert response.json() == {"result": 5}
