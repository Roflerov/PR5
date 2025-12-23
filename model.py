from pydantic import BaseModel
from typing import List

# Персонализация — имя разработчика:
DEVELOPER_NAME = "Крутяев Леонид"

class Todo(BaseModel):
    id: int
    item: str

    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "item": "Пример задачи из схемы!"
            }
        }

# Модель для запроса обновления / создания без ID (used for PUT body)
class TodoItem(BaseModel):
    item: str

    class Config:
        schema_extra = {
            "example": {
                "item": "Обновлённая задача"
            }
        }

# Модель ответа для списка (скрываем id, если требуется)
class TodoItems(BaseModel):
    todos: List[TodoItem]

    class Config:
        schema_extra = {
            "example": {
                "todos": [
                    {"item": "Задача 1"},
                    {"item": "Задача 2"}
                ]
            }
        }
