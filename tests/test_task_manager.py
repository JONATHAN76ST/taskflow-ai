# Prompt used for the automated tests:
# "Olá! Você consegue me ajudar a desenvolver um sistema de gerenciamento de tarefas em Python, utilizando Streamlit, Pytest e GitHub Actions?"
# "Revise o projeto atual TaskFlow AI e corrija o erro TaskValidationError: Status inválido. Verifique as funções de cadastro, atualização, exclusão e listagem de tarefas. Garanta que os testes utilizem um banco de dados temporário."

import pytest

from task_manager import (
    STATUSES,
    TaskNotFoundError,
    TaskValidationError,
    create_task,
    delete_task,
    list_tasks,
    update_task,
)


def test_create_update_filter_and_delete_task(tmp_path):
    db_path = tmp_path / "tasks.db"
    task_id = create_task(
        "  Preparar release  ",
        "Validar a versão",
        "Alta",
        "2026-12-31",
        db_path,
    )

    created = list_tasks(db_path=db_path)[0]
    assert created.id == task_id
    assert created.title == "Preparar release"
    assert created.status == "Pendente"
    assert created.due_date == "2026-12-31"

    update_task(
        task_id,
        "Preparar release v2",
        "Revisar testes",
        "Em andamento",
        "Média",
        None,
        db_path,
    )
    updated = list_tasks(status="Em andamento", search="testes", db_path=db_path)
    assert len(updated) == 1
    assert updated[0].title == "Preparar release v2"
    assert updated[0].due_date is None
    assert list_tasks(status="Pendente", db_path=db_path) == []

    delete_task(task_id, db_path)
    assert list_tasks(db_path=db_path) == []


@pytest.mark.parametrize(
    ("title", "priority", "due_date"),
    [
        ("  ", "Média", None),
        ("Tarefa", "Urgente", None),
        ("Tarefa", "Média", "31-12-2026"),
        ("Tarefa", "Média", "20261231"),
    ],
)
def test_create_task_rejects_invalid_values(tmp_path, title, priority, due_date):
    with pytest.raises(TaskValidationError):
        create_task(title, priority=priority, due_date=due_date, db_path=tmp_path / "tasks.db")


def test_update_and_delete_raise_for_missing_task(tmp_path):
    db_path = tmp_path / "tasks.db"
    with pytest.raises(TaskNotFoundError):
        update_task(999, "Tarefa", "", STATUSES[0], "Média", None, db_path)
    with pytest.raises(TaskNotFoundError):
        delete_task(999, db_path)


def test_search_matches_title_or_description(tmp_path):
    db_path = tmp_path / "tasks.db"
    create_task("Enviar relatório", "Conferir orçamento", db_path=db_path)
    create_task("Organizar agenda", "Sem detalhes", db_path=db_path)

    matches = list_tasks(search="orçamento", db_path=db_path)
    assert [task.title for task in matches] == ["Enviar relatório"]


def test_update_and_list_accept_status_variations(tmp_path):
    db_path = tmp_path / "tasks.db"
    task_id = create_task("Finalizar relatório", db_path=db_path)

    update_task(
        task_id,
        "Finalizar relatório",
        "",
        "  concluida  ",
        "Média",
        None,
        db_path,
    )

    filtered_tasks = list_tasks(status=" CONCLUÍDA ", db_path=db_path)
    assert len(filtered_tasks) == 1
    assert filtered_tasks[0].status == "Concluída"
    assert list_tasks(status="Todos", db_path=db_path) == filtered_tasks


def test_update_and_list_reject_unknown_status(tmp_path):
    db_path = tmp_path / "tasks.db"
    task_id = create_task("Revisar relatório", db_path=db_path)

    with pytest.raises(TaskValidationError, match="Status inválido"):
        update_task(task_id, "Revisar relatório", "", "Arquivada", "Média", None, db_path)
    with pytest.raises(TaskValidationError, match="Status inválido"):
        list_tasks(status="Arquivada", db_path=db_path)
