# Support Ticket System
Support Ticket System

support_ticket_system/
│
├── app/
│   ├── __init__.py
│   ├── config/
│   ├── api/
│   │   ├── routes/
│   │   └── schemas/
│   ├── models/
│   ├── services/
│   ├── repositories/
│   ├── exceptions/
│   └── extensions.py
│
├── migrations/
├── tests/
├── .env
├── .gitignore
├── requirements.txt
└── run.py


Entidade: Ticket
Representa um chamado de suporte.
Identificador
Título
Descrição
Prioridade
Status
Data de criação
Solicitante
Criador
Técnico responsável
Categoria

Entidade: Category
Representa a classificação dos chamados.
Identificador
Nome
Descrição
Ativa / inativa

Entidade: TicketHistory
Registra alterações realizadas nos chamados.
Identificador
Chamado relacionado
Usuário responsável pela alteração
Tipo de alteração
Valor anterior
Novo valor
Data da alteração