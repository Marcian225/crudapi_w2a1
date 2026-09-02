from fastapi import FastAPI

from routers import system, tasks

app = FastAPI()

app.include_router(system.router)
app.include_router(tasks.router)
