from fastapi import FastAPI, HTTPException
from app.models import Task

app = FastAPI()

# Временное хранилище задач (в памяти)
tasks: list[Task] = []
task_counter = 0


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks", status_code=201)
def create_task(task: Task):
    global task_counter
    task_counter += 1
    task.id = task_counter
    tasks.append(task)
    return task