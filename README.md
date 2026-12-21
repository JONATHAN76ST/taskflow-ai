# Gerenciador de Tarefas

Aplicação de gerenciamento de tarefas feita com Python, Streamlit e SQLite.

## Recursos

- Criar, editar e excluir tarefas
- Acompanhar status e prioridade
- Definir prazo opcional no formato `AAAA-MM-DD`
- Filtrar por status e pesquisar título ou descrição
- Persistir os dados localmente em `tasks.db`

## Executar localmente

Requer Python 3.11 ou superior.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py
```

## Testes

```powershell
python -m pytest
```

O GitHub Actions executa os testes em cada push e pull request.
