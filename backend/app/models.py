"""Опис таблиць бази.

Task — одне завдання в планувальнику.
  id             int, ставиться автоматично
  title          str  — назва
  estimate_hours float — скільки годин закладаєш
  due_date       date  — до якої дати
  status         str  — "todo" | "in_progress" | "done"  (за замовчуванням "todo")
  priority       int  — 1..3  (за замовчуванням 2)
  created_at     datetime — коли створено

Категорії, проєкти, "ємність дня" тут поки НЕ додаємо.
"""

# TODO (крок 2): from sqlmodel import SQLModel, Field
# TODO (крок 2): class Task(SQLModel, table=True): ...
