"""
TOPIC 4: Authentication & JWT Security
Run:  uvicorn 04_auth_jwt:app --reload

Flow to demo in /docs:
  1. POST /login with username=alice password=secret  -> get a token
  2. Click the green "Authorize" button, paste the token
  3. GET /me  -> works only WITH the token
"""
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError

app = FastAPI()

SECRET_KEY = "change-this-secret"   # keep in env vars in real apps
ALGORITHM = "HS256"

# Fake user store (password would be hashed in real life)
USERS = {"alice": "secret"}

# Tells FastAPI where the login endpoint is (for the Authorize button)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def create_token(username: str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload = {"sub": username, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# Dependency: reads the token from the header and verifies it
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except JWTError:
        raise HTTPException(401, "Invalid or expired token")


@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    if USERS.get(form.username) != form.password:
        raise HTTPException(401, "Wrong username or password")
    return {"access_token": create_token(form.username), "token_type": "bearer"}


@app.get("/me")     # protected route
def me(user: str = Depends(get_current_user)):
    return {"message": f"You are logged in as {user}"}
