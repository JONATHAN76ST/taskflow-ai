"""SQLite-backed task management operations."""

# Prompt used for the main operations:
# "Olá! Você consegue me ajudar a desenvolver um sistema de gerenciamento de tarefas em Python, utilizando Streamlit, Pytest e GitHub Actions?"
# Follow-up prompt:
# "Revise o projeto atual TaskFlow AI e corrija o erro TaskValidationError: Status inválido. Verifique as funções de cadastro, atualização, exclusão e listagem de tarefas. Garanta que os testes utilizem um banco de dados temporário."

from __future__ import annotations

import sqlite3
import unicodedata
from contextlib import closing
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path

DEFAULT_DB_PATH = Path("tasks.db")
STATUSES = ("Pendente", "Em andamento", "Concluída")
PRIORITIES = ("Baixa", "Média", "Alta")


class TaskValidationError(ValueError):
    """Raised when a task contains invalid data."""


class TaskNotFoundError(LookupError):
    """Raised when an operation references a missing task."""


def _status_key(status: str) -> str:
    decomposed = unicodedata.normalize("NFKD", status).casefold()
    without_accents = "".join(
        character for character in decomposed if not unicodedata.combining(character)
    )
    return " ".join(without_accents.split())


_STATUS_BY_KEY = {_status_key(status): status for status in STATUSES}


def _normalize_status(status: str) -> str:
    if not isinstance(status, str):
        raise TaskValidationError("Status inválido.")
    canonical_status = _STATUS_BY_KEY.get(_status_key(status))
    if canonical_status is None:
        raise TaskValidationError("Status inválido.")
    return canonical_status


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    description: str
    status: str
    priority: str
    due_date: str | None
    created_at: str


def initialize_database(db_path: str | Path = DEFAULT_DB_PATH) -> None:
    """Create the task table if it does not exist."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL,
                priority TEXT NOT NULL,
                due_date TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def _validate_task(
    title: str, status: str, priority: str, due_date: str | None
) -> tuple[str, str, str | None]:
    cleaned_title = title.strip()
    if not cleaned_title:
        raise TaskValidationError("O título da tarefa não pode ficar vazio.")
    canonical_status = _normalize_status(status)
    if priority not in PRIORITIES:
        raise TaskValidationError("Prioridade inválida.")
    cleaned_due_date = due_date.strip() if due_date else None
    if cleaned_due_date:
        try:
            parsed_due_date = date.fromisoformat(cleaned_due_date)
        except ValueError as error:
            raise TaskValidationError("O prazo deve estar no formato AAAA-MM-DD.") from error
        if parsed_due_date.isoformat() != cleaned_due_date:
            raise TaskValidationError("O prazo deve estar no formato AAAA-MM-DD.")
    else:
        cleaned_due_date = None
    return cleaned_title, canonical_status, cleaned_due_date


def _task_from_row(row: sqlite3.Row) -> Task:
    return Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        status=row["status"],
        priority=row["priority"],
        due_date=row["due_date"],
        created_at=row["created_at"],
    )


def create_task(
    title: str,
    description: str = "",
    priority: str = "Média",
    due_date: str | None = None,
    db_path: str | Path = DEFAULT_DB_PATH,
) -> int:
    """Create a task and return its database ID."""
    title, _, due_date = _validate_task(title, "Pendente", priority, due_date)
    initialize_database(db_path)
    with closing(sqlite3.connect(db_path)) as connection, connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, description, status, priority, due_date, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                title,
                description.strip(),
                "Pendente",
                priority,
                due_date,
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        return int(cursor.lastrowid)


def list_tasks(
    status: str | None = None,
    search: str = "",
    db_path: str | Path = DEFAULT_DB_PATH,
) -> list[Task]:
    """Return tasks, optionally filtered by status and title/description."""
    initialize_database(db_path)
    query = "SELECT * FROM tasks"
    conditions: list[str] = []
    parameters: list[str] = []
    if status is not None:
        if not isinstance(status, str):
            raise TaskValidationError("Status inválido.")
        if status.strip() and status.strip().casefold() != "todos":
            status = _normalize_status(status)
            conditions.append("status = ?")
            parameters.append(status)
    if search.strip():
        conditions.append("(title LIKE ? OR description LIKE ?)")
        search_term = f"%{search.strip()}%"
        parameters.extend((search_term, search_term))
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    query += " ORDER BY id DESC"
    with closing(sqlite3.connect(db_path)) as connection, connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(query, parameters).fetchall()
    return [_task_from_row(row) for row in rows]


def update_task(
    task_id: int,
    title: str,
    description: str,
    status: str,
    priority: str,
    due_date: str | None,
    db_path: str | Path = DEFAULT_DB_PATH,
) -> None:
    """Update an existing task."""
    title, status, due_date = _validate_task(title, status, priority, due_date)
    initialize_database(db_path)
    with closing(sqlite3.connect(db_path)) as connection, connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET title = ?, description = ?, status = ?, priority = ?, due_date = ?
            WHERE id = ?
            """,
            (title, description.strip(), status, priority, due_date, task_id),
        )
        if cursor.rowcount == 0:
            raise TaskNotFoundError(f"A tarefa {task_id} não foi encontrada.")


def delete_task(task_id: int, db_path: str | Path = DEFAULT_DB_PATH) -> None:
    """Delete an existing task."""
    initialize_database(db_path)
    with closing(sqlite3.connect(db_path)) as connection, connection:
        cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            raise TaskNotFoundError(f"A tarefa {task_id} não foi encontrada.")
