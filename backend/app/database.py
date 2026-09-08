"""Підключення до бази SQLite.

Тут мають з'явитися:
  DATABASE_URL = "sqlite:///data/planner.db"   # файл лежить у backend/data/
  engine       = create_engine(DATABASE_URL, echo=True)
  init_db()     — SQLModel.metadata.create_all(engine); викликається один раз при старті
  get_session() — віддає сесію БД на один запит (використовується як залежність FastAPI)
"""

# TODO (крок 1): from sqlmodel import SQLModel, create_engine, Session
# TODO (крок 1): створити engine
# TODO (крок 2): def init_db() -> None: ...
# TODO (крок 3): def get_session(): with Session(engine) as session: yield session
