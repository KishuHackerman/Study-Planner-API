from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks = [
    {"id": 1, "title": "Finish COMP assignment", "completed": False},
    {"id": 2, "title": "Study networking basics", "completed": True}
]


class Task(BaseModel):
    id: int
    title: str
    completed: bool


class TaskUpdate(BaseModel):
    title: str
    completed: bool


@app.get("/")
def home():
    return {"message": "Welcome to the Study Planner API!"}


@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return {"task": task}

    raise HTTPException(status_code=404, detail="Task not found")


@app.post("/tasks")
def create_task(task: Task):
    for existing_task in tasks:
        if existing_task["id"] == task.id:
            raise HTTPException(status_code=400, detail="Task id already exists")

    tasks.append(task.model_dump())
    return {"message": "Task added!", "task": task}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = updated_task.title
            task["completed"] = updated_task.completed
            return {"message": "Task updated!", "task": task}

    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(index)
            return {"message": "Task deleted!", "task": deleted_task}

    raise HTTPException(status_code=404, detail="Task not found")