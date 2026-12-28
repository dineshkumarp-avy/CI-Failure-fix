"""
TOPIC 1: Dependency Injection (Depends)
Run:  uvicorn 01_dependency_injection:app --reload
Test: http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, Depends

app = FastAPI()


# ---- A dependency is just a function -------------------------------
# This common logic ("who is asking?") is written ONCE and reused
# in many routes, instead of copy-pasting it everywhere.
def get_current_user():
    # In real life you'd read a token here. We keep it simple.
    return {"username": "alice", "role": "admin"}


# Dependencies can take query params too (pagination is a classic case)
def pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


# ---- Inject with Depends() -----------------------------------------
@app.get("/profile")
def profile(user=Depends(get_current_user)):
    return {"message": f"Hello {user['username']}", "role": user["role"]}


@app.get("/items")
def list_items(page=Depends(pagination)):
    return {"showing_from": page["skip"], "count": page["limit"]}
