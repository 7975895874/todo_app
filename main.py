from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# In-memory list for storing todos
todos: List["TodoItem"] = []


# Data model
class TodoItem(BaseModel):
    id: int
    task: str
    done: bool = False


# 1. List all todos
@app.get("/todos", response_model=List[TodoItem])
def get_todos():
    return todos


# 2. Add a new todo
@app.post("/todos", response_model=TodoItem)
def add_todo(todo: TodoItem):
    # Check duplicate ID
    for t in todos:
        if t.id == todo.id:
            raise HTTPException(status_code=400, detail="Todo with this ID already exists")
    todos.append(todo)
    return todo


# 3. Update a todo
@app.put("/todos/{id}", response_model=TodoItem)
def update_todo(id: int, todo: TodoItem):
    for i, t in enumerate(todos):
        if t.id == id:
            todos[i] = todo
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


# 4. Delete a todo
@app.delete("/todos/{id}")
def delete_todo(id: int):
    for i, t in enumerate(todos):
        if t.id == id:
            todos.pop(i)
            return {"message": "Deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")