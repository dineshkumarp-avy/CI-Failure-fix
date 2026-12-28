"""
TOPIC 7: Async Programming
Run:  uvicorn 07_async:app --reload

Open TWO browser tabs at the same time and hit /async in both:
they finish together (~2s). Do the same with /sync: the second
tab waits for the first (~4s total). That's the whole idea.
"""
import asyncio
import time
from fastapi import FastAPI

app = FastAPI()


@app.get("/sync")
def slow_sync():
    time.sleep(2)            # BLOCKS the worker — others must wait
    return {"type": "sync", "message": "Done after 2s (blocking)"}


@app.get("/async")
async def slow_async():
    await asyncio.sleep(2)   # frees the worker to handle others
    return {"type": "async", "message": "Done after 2s (non-blocking)"}


@app.get("/parallel")
async def parallel():
    # Run three "API calls" at the same time instead of one-by-one.
    async def fake_call(name, secs):
        await asyncio.sleep(secs)
        return f"{name} done"

    results = await asyncio.gather(
        fake_call("A", 1),
        fake_call("B", 1),
        fake_call("C", 1),
    )
    return {"finished_in": "~1s not 3s", "results": results}
