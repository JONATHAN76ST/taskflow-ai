"""Streamlit interface for the task manager."""

import streamlit as st

from task_manager import (
    PRIORITIES,
    STATUSES,
    TaskNotFoundError,
    TaskValidationError,
    create_task,
    delete_task,
    list_tasks,
    update_task,
)


st.set_page_config(page_title="Gerenciador de Tarefas", page_icon="✅")
st.title("✅ Gerenciador de Tarefas")
st.caption("Organize suas tarefas, acompanhe o progresso e defina prioridades.")

with st.form("create_task", clear_on_submit=True):
    st.subheader("Nova tarefa")
    title = st.text_input("Título *")
    description = st.text_area("Descrição")
    priority = st.selectbox("Prioridade", PRIORITIES, index=1)
    due_date = st.text_input("Prazo (opcional, AAAA-MM-DD)", placeholder="2026-12-31")
    submitted = st.form_submit_button("Adicionar tarefa")

if submitted:
    try:
        create_task(title, description, priority, due_date)
        st.success("Tarefa adicionada.")
        st.rerun()
    except TaskValidationError as error:
        st.error(str(error))

st.divider()
st.subheader("Tarefas")
filter_col, search_col = st.columns(2)
with filter_col:
    status_filter = st.selectbox("Filtrar por status", ("Todos", *STATUSES))
with search_col:
    search = st.text_input("Buscar", placeholder="Título ou descrição")

tasks = list_tasks(status=status_filter, search=search)
if not tasks:
    st.info("Nenhuma tarefa encontrada. Adicione uma tarefa ou ajuste os filtros.")

for task in tasks:
    due_label = f" · Prazo: {task.due_date}" if task.due_date else ""
    with st.expander(f"{task.title} · {task.status} · Prioridade {task.priority}{due_label}"):
        with st.form(f"edit_task_{task.id}"):
            edited_title = st.text_input("Título", value=task.title, key=f"title_{task.id}")
            edited_description = st.text_area(
                "Descrição", value=task.description, key=f"description_{task.id}"
            )
            edited_status = st.selectbox(
                "Status",
                STATUSES,
                index=STATUSES.index(task.status),
                key=f"status_{task.id}",
            )
            edited_priority = st.selectbox(
                "Prioridade",
                PRIORITIES,
                index=PRIORITIES.index(task.priority),
                key=f"priority_{task.id}",
            )
            edited_due_date = st.text_input(
                "Prazo (opcional, AAAA-MM-DD)",
                value=task.due_date or "",
                key=f"due_date_{task.id}",
            )
            saved = st.form_submit_button("Salvar alterações")
        if saved:
            try:
                update_task(
                    task.id,
                    edited_title,
                    edited_description,
                    edited_status,
                    edited_priority,
                    edited_due_date,
                )
                st.success("Tarefa atualizada.")
                st.rerun()
            except TaskValidationError as error:
                st.error(str(error))
            except TaskNotFoundError as error:
                st.error(str(error))
        if st.button("Excluir tarefa", key=f"delete_{task.id}"):
            try:
                delete_task(task.id)
                st.success("Tarefa excluída.")
                st.rerun()
            except TaskNotFoundError as error:
                st.error(str(error))
