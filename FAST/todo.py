from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from uuid import UUID, uuid4

app = FastAPI()

# ---------------- MODEL ----------------

class Todo(BaseModel):
    id: UUID = uuid4()
    task: str
    completed: bool = False

# ---------------- FAKE DATABASE ----------------

todos: List[Todo] = []

# ---------------- ROUTES ----------------

# Home Route
@app.get("/")
def home():
    return {"message": "Todo API Running"}

# Get All Todos
@app.get("/todos")
def get_todos():
    return todos

# Create Todo
@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "Todo Added", "todo": todo}

# Update Todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: UUID):

    for todo in todos:
        if todo.id == todo_id:
            todo.completed = True
            return {"message": "Todo Updated", "todo": todo}

    return {"error": "Todo Not Found"}

# Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: UUID):

    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)
            return {"message": "Todo Deleted"}

    return {"error": "Todo Not Found"}