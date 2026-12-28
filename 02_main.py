"""
TOPIC 2: APIRouter & Project Modularization
This is the MAIN file. It pulls in routes from separate files.
Run:  uvicorn 02_main:app --reload

Project idea:
    02_main.py            <- app + include_router
    routers_users.py      <- /users routes
    routers_products.py   <- /products routes
"""
from fastapi import FastAPI
from routers_users import router as users_router
from routers_products import router as products_router

app = FastAPI(title="Modular App")

# Plug each module into the main app
app.include_router(users_router)
app.include_router(products_router)


@app.get("/")
def home():
    return {"message": "Welcome. Try /users or /products"}
