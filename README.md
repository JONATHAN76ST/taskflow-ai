# Gerenciador de Tarefas - TaskFlow AI

[![Testes automatizados](https://github.com/JONATHAN76ST/taskflow-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/JONATHAN76ST/taskflow-ai/actions/workflows/tests.yml)

Aplicação de gerenciamento de tarefas desenvolvida com Python, Streamlit e SQLite, com auxílio do GitHub Copilot.

Projeto acadêmico de Engenharia de Software Baseada em IA - UniFECAF.

## Recursos

- Criar, editar e excluir tarefas.
- Acompanhar status e prioridade.
- Definir prazo opcional no formato AAAA-MM-DD.
- Filtrar por status e pesquisar título ou descrição.
- Persistir os dados localmente em SQLite.

## Tecnologias utilizadas

- Python
- Streamlit
- SQLite
- GitHub Copilot
- Pytest
- GitHub Actions
- GitHub Codespaces

## Executar localmente - Windows

Requer Python 3.11 ou superior.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py
```

## Executar no GitHub Codespaces

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py
```

## Testes automatizados

```bash
python -m pytest -v
```

Resultado obtido: 9 testes aprovados.

O GitHub Actions executa os testes automaticamente a cada push e pull request.

## Autor

Jonathan Santos

Curso: Gestão da Tecnologia da Informação - UniFECAF.

