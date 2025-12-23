from fastapi import FastAPI
from todo import todo_router

app = FastAPI(title="Практическое ПЗ№5 - CRUD Todo", version="1.0")

@app.get("/")
async def welcome() -> dict:
    return {"message": "Привет, это мое FastAPI приложение! (Практическая №5)"}

app.include_router(todo_router)
