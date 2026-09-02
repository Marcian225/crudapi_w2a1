from fastapi import APIRouter
from fastapi.responses import JSONResponse

from models import TaskCreate, TaskUpdate
from store import tasks

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", summary="Retrieve all tasks")
async def get_all_tasks():
    return tasks


@router.get("/{item_id}", summary="Retrieve a specific task by ID")
async def get_task(item_id: int):
    for task in tasks:
        if task["id"] == item_id:
            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {item_id} not found"}
    )


@router.post("", status_code=201, summary="Create a new task")
async def add_task(item: TaskCreate):
    if item.title and item.title.strip():
        newid = max((task["id"] for task in tasks), default=0) + 1
        newtask = {"id": newid, "title": item.title, "done": False}
        tasks.append(newtask)
        return newtask
    else:
        return JSONResponse(
            status_code=400,
            content={"error": "Bad Request"}
        )


@router.put("/{item_id}", status_code=200, summary="Update an existing task")
async def update_task(item_id: int, item: TaskUpdate):
    if item == None or (item.title == None and item.done == None) or (item.title != None and item.title.strip() == ""):
        return JSONResponse(
                status_code=400,
                content={"error": "Empty/Invalid body"}
            )

    for task in tasks:
        if task["id"] == item_id:
            if item.title and item.title.strip():
                task["title"] = item.title

            if item.done != None:
                task["done"] = item.done

            return task

    return JSONResponse(
        status_code=404,
        content={"error": "Unknown id"}
    )


@router.delete("/{item_id}", status_code=204, summary="Delete a task")
async def delete_task(item_id: int):
    for task in tasks:
        if task["id"] == item_id:
            tasks.remove(task)
            return

    return JSONResponse(
        status_code=404,
        content={"error": "Unknown id"}
    )
