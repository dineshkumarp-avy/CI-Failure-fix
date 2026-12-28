# FastAPI Class — Runnable Examples

One small, working file per topic. Each runs on its own.

## Setup (once)
```bash
pip install -r requirements.txt
```

## How to run any example
```bash
uvicorn 01_dependency_injection:app --reload
```
Then open the auto-generated docs in a browser:  **http://127.0.0.1:8000/docs**
(You can click "Try it out" on each endpoint — great for live teaching.)

## The files

| Topic | Command | What to show |
|-------|---------|--------------|
| 1. Dependency Injection | `uvicorn 01_dependency_injection:app --reload` | `/profile`, `/items` reuse shared functions |
| 2. APIRouter / Modular  | `uvicorn 02_main:app --reload` | routes live in `routers_users.py`, `routers_products.py` |
| 3. SQLAlchemy CRUD      | `uvicorn 03_database_crud:app --reload` | create/read/update/delete students (makes `students.db`) |
| 4. Auth & JWT           | `uvicorn 04_auth_jwt:app --reload` | login → get token → use Authorize button → `/me` |
| 5. Middleware & BG Tasks| `uvicorn 05_middleware_background:app --reload` | timing header + `/signup` background email |
| 6. Env / Logging / CORS | `uvicorn 06_env_logging_cors:app --reload` | reads `.env`, prints logs, allows localhost:3000 |
| 7. Async                | `uvicorn 07_async:app --reload` | compare `/sync` vs `/async` in two tabs; `/parallel` |
| 8. Testing & Docker     | `pytest 08_test_app.py -v` | runs 2 passing tests against `08_app.py` |

## Docker (Topic 8)
```bash
docker build -t myfastapi .
docker run -p 8000:8000 myfastapi
```

## Teaching tip
For topic 7, open `/sync` in two browser tabs at once — the second waits.
Do the same with `/async` — both finish together. That single demo makes
async "click" for students.
