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



## Fundamentação teórica

### 1. Contextualização e análise do problema

A empresa fictícia apresentada no desafio enfrenta dificuldades relacionadas à produtividade, à qualidade do código e à eficiência dos processos de desenvolvimento de software.

Entre os principais problemas identificados, destacam-se:

- Desenvolvimento lento devido à execução de atividades repetitivas.
- Baixa cobertura de testes automatizados.
- Identificação tardia de erros e falhas.
- Inconsistência nos padrões de desenvolvimento.
- Retrabalho e aumento dos custos de manutenção.
- Demora no recebimento de feedback sobre alterações no código.

Diante desse cenário, foi desenvolvido o TaskFlow AI, um protótipo de gerenciamento de tarefas que demonstra a aplicação de inteligência artificial associada à automação de testes e à integração contínua.

A proposta busca equilibrar velocidade de desenvolvimento e qualidade de software, utilizando ferramentas modernas de engenharia de software.

### 2. Inteligência artificial no desenvolvimento de software

A inteligência artificial generativa vem transformando o ciclo de desenvolvimento de software, oferecendo suporte aos profissionais desde a implementação de funcionalidades até a identificação de erros, documentação e criação de testes automatizados.

O GitHub Copilot atua como um assistente de programação, interpretando instruções em linguagem natural e sugerindo soluções de código de acordo com o contexto do projeto.

Entre seus principais benefícios estão:

- Redução de atividades repetitivas.
- Agilidade na implementação de funcionalidades.
- Auxílio na identificação e correção de erros.
- Geração de testes automatizados.
- Apoio à documentação técnica.
- Sugestão de boas práticas de programação.

Entretanto, o código produzido pela inteligência artificial deve ser revisado e validado pelo desenvolvedor, pois pode apresentar erros, vulnerabilidades ou soluções inadequadas aos requisitos do sistema.

### 3. Aplicação do GitHub Copilot no TaskFlow AI

Durante o desenvolvimento do projeto, o GitHub Copilot foi utilizado como ferramenta de apoio à implementação das funcionalidades e à criação dos testes automatizados.

O prompt inicial utilizado foi:

> Olá! Você consegue me ajudar a desenvolver um sistema de gerenciamento de tarefas em Python, utilizando Streamlit, Pytest e GitHub Actions?

A partir dessa interação, foram desenvolvidas funcionalidades relacionadas ao cadastro, à consulta, à atualização e à exclusão de tarefas, utilizando operações CRUD e persistência de dados em SQLite.

Também foram implementadas validações de dados, tratamento de exceções, filtros de pesquisa e testes automatizados.

Durante a execução das verificações, foi identificado um erro de validação de status, denominado TaskValidationError.

O GitHub Copilot foi utilizado novamente para auxiliar na revisão do código e na correção do problema, incluindo a normalização de espaços, acentuação e diferenças entre letras maiúsculas e minúsculas.

Essa experiência demonstrou a importância da interação entre o desenvolvedor e a inteligência artificial, especialmente na revisão, correção e validação das soluções propostas.

### 4. Testes automatizados e qualidade de software

Os testes automatizados são fundamentais para verificar se as funcionalidades de um sistema apresentam o comportamento esperado.

Neste projeto, foi utilizado o framework Pytest para validar as regras de negócio e as operações do gerenciador de tarefas.

Os testes contemplaram:

- Cadastro de tarefas.
- Atualização de informações.
- Exclusão de tarefas.
- Listagem e filtragem.
- Validação de dados inválidos.
- Validação de datas.
- Pesquisa por título e descrição.
- Normalização de status.
- Tratamento de tarefas inexistentes.

Os testes utilizaram bancos de dados temporários, evitando alterações nos dados reais da aplicação.

Ao final da execução, os nove testes automatizados foram aprovados, demonstrando o funcionamento adequado dos cenários avaliados.

### 5. Integração contínua e GitHub Actions

A integração contínua, conhecida como CI (Continuous Integration), consiste na integração frequente de alterações ao repositório, acompanhada de verificações automatizadas.

O GitHub Actions permite configurar fluxos de trabalho que executam atividades automaticamente quando determinados eventos ocorrem no repositório.

No TaskFlow AI, foi implementado um workflow no arquivo:

.github/workflows/tests.yml

O fluxo de integração contínua foi configurado para:

1. Identificar alterações enviadas ao repositório.
2. Preparar o ambiente Python.
3. Instalar as dependências do projeto.
4. Executar os testes automatizados com Pytest.
5. Apresentar o resultado das verificações.

O badge de status presente neste README permite acompanhar visualmente o resultado da última execução do workflow.

A integração contínua contribui para a identificação antecipada de erros, redução de retrabalho e manutenção da qualidade do código.

Embora o conceito de CI/CD também contemple entrega e implantação contínuas, o escopo deste protótipo está concentrado na integração contínua e na automação dos testes.

### 6. Arquitetura da solução

O projeto foi estruturado utilizando tecnologias complementares:

| Tecnologia | Finalidade |
| --- | --- |
| Python | Implementação das regras de negócio |
| Streamlit | Interface gráfica da aplicação |
| SQLite | Armazenamento das tarefas |
| GitHub Copilot | Desenvolvimento assistido por IA |
| Pytest | Testes automatizados |
| Git | Controle de versionamento |
| GitHub | Hospedagem do código-fonte |
| GitHub Actions | Integração contínua |
| GitHub Codespaces | Ambiente de desenvolvimento em nuvem |

A separação entre interface, regras de negócio e testes facilita a organização, manutenção e evolução do sistema.

### 7. Estudo de caso real: Grupo Boticário

O Grupo Boticário é uma empresa brasileira que adotou ferramentas do GitHub para modernizar seus processos de engenharia de software.

Antes da padronização, a organização enfrentava dificuldades relacionadas à fragmentação de ferramentas e à complexidade dos ambientes de desenvolvimento.

A empresa passou a utilizar o GitHub Copilot como assistente de programação e o GitHub Actions para automatizar processos de desenvolvimento.

Segundo o estudo de caso publicado pelo GitHub, foram registrados os seguintes resultados:

- 94% dos desenvolvedores relataram maior produtividade com o GitHub Copilot.
- 90% relataram menor esforço em atividades repetitivas.
- Mais de dois milhões de linhas de código sugeridas pelo Copilot foram aceitas durante 2024.

Esses resultados demonstram o potencial da inteligência artificial para auxiliar equipes de desenvolvimento e reduzir esforços operacionais.

É importante destacar que os indicadores de produtividade foram relatados pelos profissionais e divulgados em um estudo de caso do próprio fornecedor da tecnologia.

A experiência do Grupo Boticário apresenta relação direta com a proposta do TaskFlow AI, que combina desenvolvimento assistido por inteligência artificial e automação de verificações para melhorar o processo de engenharia de software.

Fonte:

https://github.com/customer-stories/grupoboticario

### 8. Resultados obtidos

O desenvolvimento do TaskFlow AI apresentou os seguintes resultados:

| Indicador | Resultado |
| --- | --- |
| Aplicação Streamlit | Em funcionamento |
| Persistência de dados | SQLite |
| Testes automatizados executados | 9 |
| Testes aprovados | 9 |
| Testes reprovados | 0 |
| Taxa de aprovação dos testes | 100% |
| Integração contínua | Executada com sucesso |
| Repositório GitHub | Público |
| Badge de status | Ativo |

A taxa de aprovação de 100% corresponde aos nove testes executados, não representando necessariamente cobertura integral do código ou ausência de todos os possíveis defeitos.

Não foi realizada uma comparação quantitativa do tempo de desenvolvimento com e sem inteligência artificial.

### 9. Dificuldades encontradas

Durante a implementação do projeto, foram identificadas dificuldades relacionadas à instalação de dependências no ambiente local, especialmente erros de validação de certificados SSL no acesso ao PyPI.

Como alternativa, foi utilizado o GitHub Codespaces, permitindo executar o projeto em um ambiente de desenvolvimento em nuvem sem desabilitar as verificações de segurança.

Também foram identificadas inconsistências na validação de status das tarefas, posteriormente corrigidas com auxílio do GitHub Copilot e verificadas por testes automatizados.

Essas dificuldades contribuíram para o aprendizado sobre resolução de problemas, configuração de ambientes, segurança e validação de software.

### 10. Considerações finais

O desenvolvimento do TaskFlow AI demonstrou como a inteligência artificial pode ser integrada às práticas modernas de engenharia de software.

A utilização do GitHub Copilot auxiliou na implementação de funcionalidades, identificação de problemas e criação de testes, enquanto o GitHub Actions permitiu automatizar as verificações do projeto.

A combinação dessas ferramentas apresenta potencial para aumentar a produtividade, reduzir atividades repetitivas e melhorar a confiabilidade das entregas.

Entretanto, a inteligência artificial não substitui a responsabilidade técnica do desenvolvedor. A revisão humana, os testes automatizados e as boas práticas de segurança continuam sendo indispensáveis.

Conclui-se que a adoção responsável da inteligência artificial, associada à integração contínua, representa uma estratégia relevante para melhorar os processos de desenvolvimento de software.

## Referências bibliográficas

- GITHUB. Grupo Boticário stays ahead of the curve with GitHub Copilot. Disponível em: https://github.com/customer-stories/grupoboticario

- GITHUB. GitHub Copilot. Disponível em: https://github.com/features/copilot

- GITHUB. Documentação do GitHub Actions. Disponível em: https://docs.github.com/en/actions

- PYTEST. Documentação oficial. Disponível em: https://docs.pytest.org/

- STREAMLIT. Documentação oficial. Disponível em: https://docs.streamlit.io/

- FOWLER, Martin. Test Coverage. Disponível em: https://martinfowler.com/bliki/TestCoverage.html

Acesso em: 21 de dezembro de 2026.
