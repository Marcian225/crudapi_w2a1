from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from sqlmodel import Session, SQLModel, select

from database import Task, get_session, init_db


class TaskCreate(SQLModel):
    title: str | None = None


class TaskUpdate(SQLModel):
    title: str | None = None
    done: bool | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health",summary = "Health check endpoint")
async def health_check():
    return { "status": "ok" }

@app.get("/tasks", summary="Retrieve all tasks")
async def get_all_tasks(session: Session = Depends(get_session)):
    return session.exec(select(Task)).all()

@app.get("/tasks/{item_id}", summary="Retrieve a specific task by ID")
async def get_task(item_id: int, session: Session = Depends(get_session)):
    task = session.exec(select(Task).where(Task.id == item_id)).first()
    if task:
        return task

    return JSONResponse(
        status_code = 404,
        content = {"error": f"Task {item_id} not found"}
    )

@app.post("/tasks", status_code=201, summary="Create a new task")
async def add_task(item: TaskCreate, session: Session = Depends(get_session)):
    if item.title and item.title.strip():
        newtask = Task(title=item.title, done=False)
        session.add(newtask)
        session.commit()
        session.refresh(newtask)
        return newtask
    else:
        return JSONResponse(
            status_code = 400,
            content = {"error": "Bad Request"}
        )

@app.put("/tasks/{item_id}", status_code = 200, summary="Update an existing task")
async def update_task(item_id: int, item: TaskUpdate, session: Session = Depends(get_session)):
    if item == None or (item.title == None and item.done == None) or (item.title != None and item.title.strip() == ""):
        return JSONResponse(
                status_code = 400,
                content = {"error": "Empty/Invalid body"}
            )

    task = session.exec(select(Task).where(Task.id == item_id)).first()
    if not task:
        return JSONResponse(
            status_code = 404,
            content = {"error": "Unknown id"}
        )

    if item.title and item.title.strip():
        task.title = item.title

    if item.done != None:
        task.done = item.done

    session.add(task)
    session.commit()
    session.refresh(task)
    return task

@app.delete("/tasks/{item_id}", status_code = 204, summary="Delete a task")
async def delete_task(item_id: int, session: Session = Depends(get_session)):
    task = session.exec(select(Task).where(Task.id == item_id)).first()
    if not task:
        return JSONResponse(
            status_code = 404,
            content = {"error": "Unknown id"}
        )

    session.delete(task)
    session.commit()
    return
