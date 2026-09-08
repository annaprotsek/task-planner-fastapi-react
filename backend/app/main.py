"""FastAPI-застосунок: маршрути API (лише JSON, без HTML).

Маршрути:
  GET    /api/tasks         — список завдань
  POST   /api/tasks         — створити завдання
  PATCH  /api/tasks/{id}    — змінити статус або поля
  DELETE /api/tasks/{id}    — видалити (опційно, пізніше)

Запуск:  uvicorn app.main:app --reload
Тест:    http://localhost:8000/docs
"""

# TODO (крок 1): from fastapi import FastAPI, Depends, HTTPException
# TODO (крок 1): app = FastAPI(title="Планувальник навантаження")
# TODO (крок 1): при старті викликати init_db() з app.database
# TODO (крок 6): from fastapi.middleware.cors import CORSMiddleware
#               дозволити origin "http://localhost:5173" (сервер Vite)
# TODO (крок 3): @app.get("/api/tasks")           -> список Task
# TODO (крок 4): @app.post("/api/tasks")          -> створити Task
# TODO (крок 5): @app.patch("/api/tasks/{task_id}") -> оновити Task
