# FastAPI Class — Execution Guide

A do-this-see-that walkthrough for every example. Follow top to bottom in class,
or jump to any topic. Every command is meant to be run from **inside the
`fastapi_class` folder**.

---

## 0. One-time setup (do this before class)

```bash
# 1. Go into the folder
cd fastapi_class

# 2. (Recommended) make a clean virtual environment
python -m venv venv

# Activate it:
#   Windows:     venv\Scripts\activate
#   Mac/Linux:   source venv/bin/activate

# 3. Install everything
pip install -r requirements.txt
```

**Check it worked:**
```bash
uvicorn --version
```
You should see a version number. If "command not found", the install failed —
re-run step 3.

---

## How every example works (the pattern)

1. **Start** a file:  `uvicorn <filename_without_.py>:app --reload`
2. **Open** in browser:  `http://127.0.0.1:8000/docs`
3. **Try** endpoints with the "Try it out" button.
4. **Stop** the server:  press `Ctrl + C` in the terminal.

> You can only run ONE server on port 8000 at a time. Always `Ctrl + C` the
> current one before starting the next topic.

The `--reload` flag means: edit the file, save, and the server restarts itself.
Great for live coding.

---

## Topic 1 — Dependency Injection

**Run:**
```bash
uvicorn 01_dependency_injection:app --reload
```
**Open:** http://127.0.0.1:8000/docs

**Do this:**
- Expand `GET /profile` → "Try it out" → "Execute".
  - Expected: `{"message": "Hello alice", "role": "admin"}`
- Expand `GET /items` → "Try it out" → leave defaults → "Execute".
  - Expected: `{"showing_from": 0, "count": 10}`
  - Change `skip` to 20 and `limit` to 5, execute again → numbers update.

**Teaching point:** `get_current_user` and `pagination` are written once and
"injected" into routes with `Depends()`. Change the function once, every route
that uses it updates. Stop with `Ctrl + C`.

---

## Topic 2 — APIRouter & Project Modularization

**Run:**
```bash
uvicorn 02_main:app --reload
```
**Open:** http://127.0.0.1:8000/docs

**Do this:**
- Notice routes are grouped under **Users** and **Products** tags.
- `GET /users/` → Execute → list of two users.
- `GET /users/{user_id}` → type `1` → Execute.
- `GET /products/` → Execute → list of products.

**Teaching point:** Open `routers_users.py` and `routers_products.py` side by
side. The routes live in separate files; `02_main.py` just calls
`app.include_router(...)`. This is how real projects stay organized.
Stop with `Ctrl + C`.

---

## Topic 3 — SQLAlchemy CRUD (database)

**Run:**
```bash
uvicorn 03_database_crud:app --reload
```
A file `students.db` appears in the folder the first time — that's the database.

**Open:** http://127.0.0.1:8000/docs

**Do the full CRUD cycle:**
1. `POST /students` → "Try it out" → set body to:
   ```json
   { "name": "Ravi", "grade": "A" }
   ```
   Execute → returns the student with an `id` (e.g. 1).
2. `GET /students` → Execute → see Ravi in a list.
3. `GET /students/1` → type `1` → Execute → see just Ravi.
4. `PUT /students/1` → body `{ "name": "Ravi", "grade": "A+" }` → Execute →
   grade is now "A+".
5. `DELETE /students/1` → Execute → `{"deleted": 1}`.
6. `GET /students` again → empty list.
7. Ask for `GET /students/99` → returns **404 Student not found**.

**Teaching point:** One Python class (`Student`) = one table. The `get_db`
dependency hands each request its own session and closes it after.
Stop with `Ctrl + C`.

> To reset the data, just delete the `students.db` file.

---

## Topic 4 — Authentication & JWT

**Run:**
```bash
uvicorn 04_auth_jwt:app --reload
```
**Open:** http://127.0.0.1:8000/docs

**Do this (the login flow):**
1. `GET /me` first WITHOUT logging in → "Try it out" → Execute →
   **401 Invalid or expired token**. (Show them it's protected.)
2. `POST /login` → "Try it out". In the form fields enter:
   - username: `alice`
   - password: `secret`
   Execute → copy the long `access_token` value from the response.
3. Click the green **Authorize** button (top-right of the page).
   Paste the token, click Authorize, then Close.
4. `GET /me` again → Execute → now returns
   `{"message": "You are logged in as alice"}`.

**Teaching point:** Login returns a signed token. The browser sends it on every
later request; the server verifies it with the secret key. No password is sent
after login. Wrong password at step 2 → 401. Stop with `Ctrl + C`.

---

## Topic 5 — Middleware & Background Tasks

**Run:**
```bash
uvicorn 05_middleware_background:app --reload
```
**Open:** http://127.0.0.1:8000/docs

**Middleware demo:**
- `GET /` → Execute. In the response, open **"Response headers"** and point out
  `x-process-time` — every request is timed automatically.
- Look at your **terminal**: it prints the method, path, and time for each call.

**Background task demo:**
- `POST /signup` → set `email` to `test@mail.com` → Execute.
  - The response comes back **instantly**: "Confirmation email on its way."
  - Now watch the terminal — about **3 seconds later** it prints
    `[background] Email sent to test@mail.com`.

**Teaching point:** Middleware wraps every request (before + after). The
background task runs *after* the user already got their response, so slow work
(email, reports) doesn't make them wait. Stop with `Ctrl + C`.

---

## Topic 6 — Environment Variables, Logging & CORS

**Run:**
```bash
uvicorn 06_env_logging_cors:app --reload
```
**Open:** http://127.0.0.1:8000/docs

**Do this:**
- `GET /` → Execute → returns the `db_url` value that came from the `.env` file
  (not hard-coded in Python).
- Watch the **terminal**: you'll see formatted log lines —
  an `INFO` line and a `WARNING` line — each time you hit `/`.

**Show the `.env` file:** open it; point out `DATABASE_URL` and `SECRET_KEY`
live there, separate from the code. In real projects `.env` is never committed
to git.

**CORS point (explain, no UI needed):** the app allows `http://localhost:3000`
(a React/Vue dev server) to call this API. Without CORS, the browser would block
that cross-origin request. Stop with `Ctrl + C`.

---

## Topic 7 — Async Programming (the highlight demo)

**Run:**
```bash
uvicorn 07_async:app --reload
```

**The two-tab demo (do this live — it's the best moment):**
1. Open **two** browser tabs.
2. In both, go to `http://127.0.0.1:8000/sync` and hit Enter at nearly the same
   time. The second tab waits for the first → together about **4 seconds**.
3. Now do the same with `http://127.0.0.1:8000/async` in both tabs → they finish
   **together in ~2 seconds**.

**Bonus:** open `http://127.0.0.1:8000/parallel` → three 1-second "API calls"
run at once and finish in ~1 second, not 3.

**Teaching point:** `time.sleep` (sync) blocks the worker so others wait.
`await asyncio.sleep` (async) frees the worker to serve others meanwhile. Async
shines for waiting on databases and external APIs. Stop with `Ctrl + C`.

---

## Topic 8 — Testing & Docker

### Testing with Pytest
No server needed. Just run:
```bash
pytest 08_test_app.py -v
```
**Expected output:**
```
08_test_app.py::test_home PASSED
08_test_app.py::test_add  PASSED
2 passed
```

**Teaching point:** `TestClient` calls the API in-memory — no running server
required. Show a failing test live: open `08_app.py`, change `a + b` to `a - b`,
save, re-run `pytest` → `test_add` now FAILS. Change it back. That's how tests
catch bugs before deployment.

### Docker (only if Docker is installed)
```bash
# Build the image
docker build -t myfastapi .

# Run the container
docker run -p 8000:8000 myfastapi
```
Then open http://127.0.0.1:8000/docs — same app, now running inside a container.
Stop with `Ctrl + C`.

**Teaching point:** The `Dockerfile` packages the app + its dependencies into one
image that runs identically on any machine. No "works on my laptop" problems.

---

## Quick reference (cheat sheet)

| Topic | Command | Open |
|-------|---------|------|
| 1 Dependency Injection | `uvicorn 01_dependency_injection:app --reload` | /docs |
| 2 APIRouter            | `uvicorn 02_main:app --reload` | /docs |
| 3 Database CRUD        | `uvicorn 03_database_crud:app --reload` | /docs |
| 4 Auth & JWT           | `uvicorn 04_auth_jwt:app --reload` | /docs |
| 5 Middleware & BG      | `uvicorn 05_middleware_background:app --reload` | /docs |
| 6 Env/Logging/CORS     | `uvicorn 06_env_logging_cors:app --reload` | /docs |
| 7 Async                | `uvicorn 07_async:app --reload` | /sync, /async, /parallel |
| 8 Testing              | `pytest 08_test_app.py -v` | (terminal) |
| 8 Docker               | `docker build -t myfastapi .` then `docker run -p 8000:8000 myfastapi` | /docs |

---

## Troubleshooting

| Problem | Fix |
|--------|-----|
| `command not found: uvicorn` | Activate the venv, then `pip install -r requirements.txt`. |
| `Address already in use` / port 8000 busy | A previous server is still running. `Ctrl + C` it, or run on another port: `--port 8001`. |
| `ModuleNotFoundError` | You're in the wrong folder, or didn't install requirements. `cd` into `fastapi_class` and re-install. |
| Changes don't show up | Make sure you started with `--reload` and **saved** the file. |
| `/docs` page won't load | Check the terminal for the actual address. It must say `Uvicorn running on http://127.0.0.1:8000`. |
| Topic 4: `python-multipart` error | `pip install python-multipart` (it's already in requirements.txt). |
| Want to reset the database (Topic 3) | Delete the `students.db` file and restart. |

**To stop any running server:** click the terminal and press `Ctrl + C`.
