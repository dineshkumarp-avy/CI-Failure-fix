"""
TOPIC 5: Middleware & Background Tasks
Run:  uvicorn 05_middleware_background:app --reload

- Middleware runs BEFORE and AFTER every request (great for logging/timing).
- Background tasks run AFTER the response is sent (email, reports...).
"""
import time
from fastapi import FastAPI, BackgroundTasks, Request

app = FastAPI()


# ---- MIDDLEWARE: times every request and adds a header -------------
@app.middleware("http")
async def add_timing(request: Request, call_next):
    start = time.time()
    response = await call_next(request)        # run the actual route
    duration = time.time() - start
    response.headers["X-Process-Time"] = f"{duration:.4f}s"
    print(f"{request.method} {request.url.path} took {duration:.4f}s")
    return response


# ---- BACKGROUND TASK: the slow work happens after the reply --------
def send_email(address: str):
    time.sleep(3)                              # pretend this is slow
    print(f"[background] Email sent to {address}")


@app.post("/signup")
def signup(email: str, tasks: BackgroundTasks):
    # User gets an instant response; email is sent in the background.
    tasks.add_task(send_email, email)
    return {"message": "Signup successful. Confirmation email on its way."}


@app.get("/")
def home():
    return {"message": "Check response headers for X-Process-Time"}
