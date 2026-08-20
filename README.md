# To-Do CRUD API

A simple in-memory to-do list API built with FastAPI.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Interactive docs available at `http://127.0.0.1:8000/docs`.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a task by id |
| PUT | `/tasks/{task_id}` | Update a task (full replace) |
| DELETE | `/tasks/{task_id}` | Delete a task |

Data is stored in memory only and is lost when the server restarts.
