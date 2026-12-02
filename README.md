# Workload Planner — FastAPI + React (work in progress)

A full-stack task planner: create tasks with an estimate, due date and priority, see them in a list, and mark them done.

> 🚧 **Work in progress** — personal learning project. The backend and frontend skeletons are in place; features are being implemented step by step (see the roadmap below).

## Stack

| Part | Technology |
|---|---|
| Backend | Python, FastAPI, SQLModel, SQLite |
| Frontend | React, Vite |

## Run for development

Backend:

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API on http://localhost:8000, docs at http://localhost:8000/docs

Frontend:

```bash
cd frontend
npm install
npm run dev
```

App on http://localhost:5173

## Roadmap

- [ ] Backend starts, `/docs` available
- [ ] `Task` model, `planner.db` created
- [ ] Task API endpoints (list, create, update)
- [ ] Task list in React
- [ ] Task form (title, estimated hours, due date, priority)
- [ ] "Done" button on each task
