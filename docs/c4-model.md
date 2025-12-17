# Modelo C4 - FastAPI XPE

Este documento apresenta a arquitetura do sistema FastAPI XPE usando o modelo C4 (Context, Containers, Components, Code).

## 📚 Sobre o Modelo C4

O modelo C4 fornece uma forma hierárquica de visualizar a arquitetura de software em diferentes níveis de abstração:
- **Context (Contexto)**: Visão geral do sistema e seus usuários
- **Container (Contêiner)**: Aplicações e armazenamentos de dados
- **Component (Componente)**: Componentes dentro de cada contêiner
- **Code (Código)**: Classes e interfaces (opcional)

---

## 1️⃣ Nível 1: Diagrama de Contexto

Mostra o sistema FastAPI XPE e suas interações com usuários e sistemas externos.

```mermaid
C4Context
    title Diagrama de Contexto - FastAPI XPE

    Person(user, "Usuário", "Usuário do sistema que gerencia clientes, produtos e pedidos")
    
    System(fastapi_xpe, "FastAPI XPE", "Sistema de gerenciamento de clientes, produtos e pedidos via API REST")
    
    Person(developer, "Desenvolvedor", "Desenvolve e mantém o sistema")
    
    System_Ext(monitoring, "Sistema de Monitoramento", "Monitora saúde e métricas da aplicação")
    
    Rel(user, fastapi_xpe, "Gerencia clientes, produtos e pedidos", "HTTP/REST")
    Rel(developer, fastapi_xpe, "Desenvolve e mantém", "Git, Docker, IDE")
    Rel(fastapi_xpe, monitoring, "Envia métricas e logs", "HTTP")
    
    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")
```

**Descrição:**
- **Usuários**: Consomem a API REST para gerenciar recursos
- **Desenvolvedores**: Mantêm e evoluem o sistema
- **Sistema de Monitoramento**: Recebe healthchecks e métricas

---

## 2️⃣ Nível 2: Diagrama de Contêineres

Mostra os contêineres (aplicações e armazenamentos) que compõem o sistema.

```mermaid
C4Container
    title Diagrama de Contêineres - FastAPI XPE

    Person(user, "Usuário", "Usuário da API")
    
    Container_Boundary(system, "FastAPI XPE") {
        Container(api, "API Application", "FastAPI, Python 3.13", "Fornece funcionalidades de CRUD via API REST")
        ContainerDb(database, "Banco de Dados", "SQLite", "Armazena clientes, produtos e pedidos")
    }
    
    System_Ext(monitoring, "Sistema de Monitoramento", "Healthchecks")
    
    Rel(user, api, "Faz requisições CRUD", "JSON/HTTPS")
    Rel(api, database, "Lê e escreve dados", "SQLAlchemy ORM")
    Rel(api, monitoring, "Envia status", "HTTP")
    
    UpdateLayoutConfig($c4ShapeInRow="2", $c4BoundaryInRow="1")
```

**Tecnologias:**
- **API Application**: FastAPI 0.124+, Python 3.13, uv, Pydantic
- **Banco de Dados**: SQLite com SQLAlchemy 2.0 (async)

---

## 3️⃣ Nível 3: Diagrama de Componentes

Mostra os componentes dentro da aplicação FastAPI e suas responsabilidades.

```mermaid
C4Component
    title Diagrama de Componentes - API Application

    Container_Boundary(api, "API Application") {
        Component(api_layer, "API Layer", "FastAPI Routers", "Endpoints REST para clientes, produtos e pedidos")
        Component(service_layer, "Service Layer", "Business Logic", "Lógica de negócio e orquestração")
        Component(repository_layer, "Repository Layer", "Data Access", "Abstração de acesso aos dados")
        Component(models, "Models", "SQLAlchemy Models", "Definições de tabelas e relacionamentos")
        Component(schemas, "Schemas", "Pydantic Models", "Validação e serialização de dados")
        Component(core, "Core", "Configuração", "Settings, Database, Exceções")
    }
    
    ContainerDb(database, "Banco de Dados", "SQLite")
    
    Person(user, "Usuário")
    
    Rel(user, api_layer, "HTTP Requests", "JSON")
    Rel(api_layer, schemas, "Valida dados")
    Rel(api_layer, service_layer, "Chama serviços")
    Rel(service_layer, repository_layer, "Acessa dados")
    Rel(repository_layer, models, "Usa models ORM")
    Rel(repository_layer, database, "SQL Queries", "SQLAlchemy")
    Rel(core, api_layer, "Fornece configuração")
    Rel(core, repository_layer, "Fornece sessão DB")
    
    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")
```

### Responsabilidades dos Componentes

#### **API Layer** (`app/api/v1/`)
- Define endpoints REST
- Gerencia requisições HTTP
- Aplica validações com Schemas
- Retorna respostas padronizadas

**Arquivos principais:**
- `clientes.py` - CRUD de clientes
- `produtos.py` - CRUD de produtos
- `pedidos.py` - CRUD de pedidos

#### **Service Layer** (`app/services/`)
- Implementa lógica de negócio
- Orquestra operações complexas
- Valida regras de negócio
- Trata exceções customizadas

**Arquivos principais:**
- `cliente_service.py`
- `produto_service.py`
- `pedido_service.py`

#### **Repository Layer** (`app/repositories/`)
- Abstrai acesso ao banco de dados
- Implementa operações CRUD genéricas
- Executa queries customizadas
- Gerencia transações

**Arquivos principais:**
- `base_repository.py` - CRUD genérico
- `cliente_repository.py`
- `produto_repository.py`
- `pedido_repository.py`

#### **Models** (`app/models/`)
- Define estrutura das tabelas
- Estabelece relacionamentos
- Configura constraints
- Mapeia objetos Python ↔ SQL

**Arquivos principais:**
- `cliente.py`
- `produto.py`
- `pedido.py`

#### **Schemas** (`app/schemas/`)
- Valida dados de entrada
- Serializa dados de saída
- Define contratos da API
- Documenta estrutura de dados

**Arquivos principais:**
- `cliente.py` - ClienteCreate, ClienteUpdate, ClienteRead
- `produto.py` - ProdutoCreate, ProdutoUpdate, ProdutoRead
- `pedido.py` - PedidoCreate, PedidoUpdate, PedidoRead

#### **Core** (`app/core/`)
- Gerencia configurações
- Fornece sessões de banco
- Define exceções customizadas
- Utilitários compartilhados

**Arquivos principais:**
- `config.py` - Settings e variáveis de ambiente
- `database.py` - Configuração SQLAlchemy
- `exceptions.py` - Exceções customizadas

---

## 4️⃣ Nível 4: Fluxo de Requisição (Sequência)

Fluxo detalhado de uma requisição típica no sistema.

```mermaid
sequenceDiagram
    actor User as Usuário
    participant API as API Layer<br/>(Router)
    participant Schema as Pydantic<br/>Schema
    participant Service as Service<br/>Layer
    participant Repo as Repository<br/>Layer
    participant Model as SQLAlchemy<br/>Model
    participant DB as SQLite<br/>Database

    User->>API: POST /api/v1/clientes
    activate API
    
    API->>Schema: Valida ClienteCreate
    activate Schema
    Schema-->>API: Dados validados
    deactivate Schema
    
    API->>Service: criar_cliente(data)
    activate Service
    
    Service->>Repo: create(cliente_data)
    activate Repo
    
    Repo->>Model: Cliente(**data)
    activate Model
    Model-->>Repo: Instância do Model
    deactivate Model
    
    Repo->>DB: INSERT INTO clientes
    activate DB
    DB-->>Repo: Cliente criado
    deactivate DB
    
    Repo-->>Service: Cliente com ID
    deactivate Repo
    
    Service-->>API: Cliente criado
    deactivate Service
    
    API->>Schema: Serializa ClienteRead
    activate Schema
    Schema-->>API: JSON Response
    deactivate Schema
    
    API-->>User: 201 Created + Cliente JSON
    deactivate API
```

### Etapas do Fluxo

1. **Validação de Entrada**: Pydantic valida o payload JSON
2. **Lógica de Negócio**: Service processa e aplica regras
3. **Acesso aos Dados**: Repository executa operação no banco
4. **Persistência**: SQLAlchemy gera e executa SQL
5. **Serialização**: Pydantic converte para JSON
6. **Resposta**: FastAPI retorna HTTP response

---

## 🏗️ Padrões de Arquitetura Utilizados

### 1. **Layered Architecture (Arquitetura em Camadas)**
```
┌─────────────────────┐
│   Presentation      │  ← API Layer (FastAPI Routers)
├─────────────────────┤
│   Business Logic    │  ← Service Layer
├─────────────────────┤
│   Data Access       │  ← Repository Layer
├─────────────────────┤
│   Database          │  ← SQLAlchemy Models + SQLite
└─────────────────────┘
```

**Benefícios:**
- ✅ Separação de responsabilidades
- ✅ Testabilidade
- ✅ Manutenibilidade
- ✅ Reutilização de código

### 2. **Repository Pattern**
- Abstrai acesso aos dados
- Isola lógica de negócio da persistência
- Facilita testes com mocks

### 3. **Dependency Injection**
- FastAPI gerencia dependências automaticamente
- Sessões de banco injetadas via `Depends()`
- Facilita testes e manutenção

### 4. **DTO Pattern (Data Transfer Objects)**
- Pydantic Schemas servem como DTOs
- Validação automática de dados
- Documentação automática da API

---

## 📊 Diagrama de Relacionamentos (ER)

```mermaid
erDiagram
    CLIENTE ||--o{ PEDIDO : "faz"
    PRODUTO ||--o{ PEDIDO : "é_vendido_em"
    
    CLIENTE {
        int id PK
        string nome
        string email UK
        string telefone
        string cpf UK
        string endereco
        datetime created_at
        datetime updated_at
    }
    
    PRODUTO {
        int id PK
        string nome
        string descricao
        decimal preco
        int estoque
        string sku UK
        datetime created_at
        datetime updated_at
    }
    
    PEDIDO {
        int id PK
        int cliente_id FK
        int produto_id FK
        int quantidade
        decimal valor_total
        string status
        datetime created_at
        datetime updated_at
    }
```

**Relacionamentos:**
- Um **Cliente** pode fazer vários **Pedidos** (1:N)
- Um **Produto** pode estar em vários **Pedidos** (1:N)
- Cada **Pedido** pertence a um **Cliente** e contém um **Produto**

---

## 🔄 Fluxo de Deploy

```mermaid
flowchart LR
    A[Código Fonte] --> B[Git Push]
    B --> C[Docker Build]
    C --> D[Docker Image]
    D --> E[Docker Container]
    E --> F[Alembic Migrations]
    F --> G[FastAPI App]
    G --> H[Produção]
    
    style A fill:#e1f5ff
    style D fill:#fff4e1
    style G fill:#e8f5e9
    style H fill:#f3e5f5
```

**Etapas:**
1. Código versionado no Git
2. Build da imagem Docker (multi-stage)
3. Container inicia e executa migrations
4. FastAPI app sobe na porta 8000
5. Healthcheck monitora aplicação

---

## 📁 Mapeamento de Diretórios

```
fastapi-xpe/
├── app/
│   ├── api/v1/          → API Layer (Routers)
│   ├── services/        → Service Layer (Business Logic)
│   ├── repositories/    → Repository Layer (Data Access)
│   ├── models/          → Models (ORM Entities)
│   ├── schemas/         → Schemas (DTOs)
│   └── core/            → Core (Config, DB, Exceptions)
├── migrations/          → Alembic Migrations
├── tests/               → Testes Automatizados
├── docs/                → Documentação (incluindo este C4)
├── Dockerfile           → Container Definition
├── docker-compose.yml   → Orchestration
└── pyproject.toml       → Dependências (uv)
```

---

## 🚀 Decisões Arquiteturais

### Por que essa arquitetura?

1. **Separação de Responsabilidades**
   - Cada camada tem um propósito claro
   - Mudanças isoladas sem efeitos colaterais

2. **Testabilidade**
   - Services e Repositories podem ser testados isoladamente
   - Mocks fáceis de implementar

3. **Escalabilidade**
   - Fácil adicionar novos recursos
   - Padrão consistente para toda a aplicação

4. **Manutenibilidade**
   - Código organizado e previsível
   - Novos desenvolvedores se adaptam rápido

### Trade-offs

| Vantagem | Custo |
|----------|-------|
| Código organizado | Mais arquivos |
| Alta testabilidade | Setup inicial maior |
| Baixo acoplamento | Mais abstrações |
| Fácil manutenção | Curva de aprendizado |

---

## 📖 Recursos Adicionais

- [C4 Model](https://c4model.com/) - Documentação oficial
- [FastAPI Architecture](https://fastapi.tiangolo.com/tutorial/) - Boas práticas
- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html) - Martin Fowler

---

**Versão**: 1.0  
**Última Atualização**: Dezembro 2025  
**Autor**: Time de Desenvolvimento FastAPI XPE
