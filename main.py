from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()

FILE_NAME = "tasks.json"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)

class Task(BaseModel):
    title: str

# Helper Functions
def load_tasks():
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

@app.get("/")
def home():
    return {"message": "Task Scheduler Running"}

@app.get("/tasks")
def get_tasks():
    return load_tasks()

@app.post("/tasks")
def add_task(task: Task):
    tasks = load_tasks()

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return new_task

@app.put("/tasks/{task_id}")
def mark_done(task_id: int):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True

    save_tasks(tasks)

    return {"message": "Task completed"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    tasks = load_tasks()

    tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(tasks)

    return {"message": "Task deleted"}