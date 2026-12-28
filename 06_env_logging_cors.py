"""
TOPIC 6: Environment Variables, Logging & CORS
Run:  uvicorn 06_env_logging_cors:app --reload

- Secrets live in a .env file, NOT in code.
- Logging records what happens (info / warning / error).
- CORS lets a frontend on another port talk to this API.
"""
import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# 1. ENV VARS — load values from a .env file sitting next to this file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///default.db")
SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")

# 2. LOGGING — set it up once, use everywhere
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()

# 3. CORS — allow these frontend origins to call us
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React/Vue dev server
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    logger.info("Home endpoint was called")
    logger.warning("This is a warning example")
    return {"db_url": DATABASE_URL, "using_secret": bool(SECRET_KEY)}
