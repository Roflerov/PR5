from fastapi import APIRouter, Path, HTTPException, status
from typing import List
import os

from model import Todo, TodoItem, TodoItems, DEVELOPER_NAME

todo_router = APIRouter()
todo_list: List[Todo] = []  # хранение в памяти (список объектов Todo)

# POST /todo - добавление
@todo_router.post("/todo", status_code=status.HTTP_201_CREATED)
async def add_todo(todo: Todo) -> dict:
    # проверяем на дубликат ID
    for t in todo_list:
        if t.id == todo.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Задача с ID {todo.id} уже существует. Обратитесь к {DEVELOPER_NAME}."
            )
    todo_list.append(todo)
    return {"message": f"Задача добавлена ({DEVELOPER_NAME}).", "todo": todo}

# GET /todo - получить список (response_model — скрываем id, если нужно)
@todo_router.get("/todo", response_model=TodoItems)
async def retrieve_todos() -> TodoItems:
    items = [TodoItem(item=t.item) for t in todo_list]
    return TodoItems(todos=items)

# GET /todo/{id} - получить одну задачу
@todo_router.get("/todo/{todo_id}")
async def get_single_todo(
    todo_id: int = Path(..., title="ID задачи для получения")
) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            return {"todo": todo}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Задача с ID {todo_id} не найдена. Обратитесь к {DEVELOPER_NAME}."
    )

# PUT /todo/{id} - обновление
@todo_router.put("/todo/{todo_id}")
async def update_todo(
    todo_data: TodoItem,
    todo_id: int = Path(..., title="ID задачи для обновления")
) -> dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.item = todo_data.item
            return {"message": f"Задача {todo_id} успешно обновлена ({DEVELOPER_NAME}).", "todo": todo}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Невозможно обновить: задача с ID {todo_id} не найдена. Обратитесь к {DEVELOPER_NAME}."
    )

# DELETE /todo/{id} - удаление одной задачи
@todo_router.delete("/todo/{todo_id}")
async def delete_single_todo(todo_id: int) -> dict:
    for index in range(len(todo_list)):
        if todo_list[index].id == todo_id:
            todo_list.pop(index)
            return {"message": f"Задача {todo_id} удалена ({DEVELOPER_NAME})."}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Невозможно удалить: задача с ID {todo_id} не найдена. Обратитесь к {DEVELOPER_NAME}."
    )

# DELETE /todo - удалить все задачи
@todo_router.delete("/todo")
async def delete_all_todo() -> dict:
    todo_list.clear()
    return {"message": f"Все задачи удалены ({DEVELOPER_NAME})."}
