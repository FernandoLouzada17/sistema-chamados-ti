# 💻 Sistema Web de Chamados de TI (Help Desk)

Aplicação web desenvolvida em **Python** com **Streamlit** e **SQLite** para gerenciamento de tickets de suporte técnico (Service Desk), implementando um **CRUD completo** e um painel de indicadores operacionais em tempo real.

🚀 **Acesse o sistema online:** [Abrir Help Desk TI](https://sistema-chamados-ti-lqhd9wautbvyb8nkzt6iz2.streamlit.app/)

## 🎯 Funcionalidades
* **Abertura de Chamados (Create):** Formulário estruturado com título, solicitante, setor, nível de prioridade e descrição detalhada.
* **Fila de Atendimento e Filtros (Read):** Visualização dinâmica dos tickets com filtros combinados por status e prioridade.
* **Gestão de Status (Update):** Atualização rápida do ciclo de vida do chamado (`Aberto`, `Em andamento` e `Resolvido`).
* **Exclusão de Registros (Delete):** Remoção controlada de tickets diretamente na interface.
* **Dashboard Operacional:** Cartões de KPI (total, abertos, em andamento e resolvidos) e gráficos de volume por setor e prioridade.

## 🛠️ Tecnologias Utilizadas
* **Python:** Lógica da aplicação e modularização (`app.py` e `database.py`).
* **SQLite:** Banco de dados relacional para persistência dos chamados (`chamados.db`).
* **Streamlit:** Construção da interface web interativa e deploy em nuvem.
* **Pandas:** Consulta e manipulação tabular dos dados vindos do banco SQL.

## 📂 Estrutura do Projeto
```text
sistema-chamados-ti/
├── app.py              # Interface web, formulários, filtros e dashboard
├── database.py         # Conexão SQLite e operações CRUD em SQL
├── chamados.db         # Banco de dados com chamados de exemplo
├── requirements.txt    # Dependências para deploy
└── README.md           # Documentação do projeto