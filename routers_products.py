"""Another route module — same pattern as users."""
from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/")
def get_products():
    return [{"id": 1, "name": "Laptop"}, {"id": 2, "name": "Phone"}]
