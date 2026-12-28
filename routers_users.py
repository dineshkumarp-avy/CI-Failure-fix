"""
A "module" of routes. Notice we use APIRouter() instead of FastAPI().
- prefix="/users"  -> every path here starts with /users
- tags=["Users"]   -> groups them nicely in /docs
"""
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/")
def get_users():
    return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]


@router.get("/{user_id}")
def get_user(user_id: int):
    return {"id": user_id, "name": "Alice"}
