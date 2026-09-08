# Anna

Планувальник робочого навантаження.

- **backend/** — API на Python (FastAPI + SQLite)
- **frontend/** — інтерфейс на React (Vite)

## Запуск для розробки

Потрібні два термінали одночасно.

### Бекенд

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Працює на http://localhost:8000 — тест API: http://localhost:8000/docs

### Фронтенд

```
cd frontend
npm install
npm run dev
```

Працює на http://localhost:5173 — з цією адресою і працюєш у браузері.

## План (перша версія)

Кожен файл містить `TODO (крок N)` — виконуй по порядку, після кожного робочого кроку роби `git commit`.

1. Бекенд запускається, `/docs` відкривається
2. `models.py`: клас `Task`, база `planner.db` створюється
3. `GET /api/tasks` — список
4. `POST /api/tasks` — створити
5. `PATCH /api/tasks/{id}` — змінити статус
6. `CORSMiddleware` для `localhost:5173`
7. Фронтенд запускається, показує сторінку
8. Проксі `/api` → `localhost:8000` працює
9. `TaskList` показує завдання з бекенда
10. `TaskForm` додає завдання
11. Кнопка «виконано» міняє статус
