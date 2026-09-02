from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

app = FastAPI(title="To-Do API")


class Task(BaseModel):
    id: int
    title: str
    completed: bool


class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1)
    completed: bool


tasks: dict[int, Task] = {}
next_id = 1


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=400, content={"detail": exc.errors()})


@app.get("/health", summary="Health check", description="Returns the API's health status.")
def health_check():
    return {"status": "ok"}


@app.post(
    "/tasks",
    response_model=Task,
    status_code=201,
    summary="Create a task",
    description="Creates a new task with the given title and completion status, and returns it with its assigned ID.",
)
def create_task(task_create: TaskCreate):
    global next_id
    task = Task(id=next_id, title=task_create.title, completed=task_create.completed)
    tasks[next_id] = task
    next_id += 1
    return task


@app.get(
    "/tasks",
    response_model=list[Task],
    summary="List tasks",
    description="Returns all tasks currently stored, optionally filtered by completion status.",
)
def get_tasks(completed: bool | None = None):
    if completed is None:
        return list(tasks.values())
    return [task for task in tasks.values() if task.completed == completed]


@app.get(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Get a task",
    description="Returns a single task by its ID, or 404 if it does not exist.",
)
def get_task(task_id: int):
    task = tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put(
    "/tasks/{task_id}",
    response_model=Task,
    summary="Update a task",
    description="Replaces the title and completion status of an existing task, or 404 if it does not exist.",
)
def update_task(task_id: int, task_update: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    task = Task(id=task_id, title=task_update.title, completed=task_update.completed)
    tasks[task_id] = task
    return task


@app.delete(
    "/tasks/{task_id}",
    status_code=204,
    summary="Delete a task",
    description="Deletes a task by its ID, or 404 if it does not exist.",
)
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[task_id]
