# FastAPI XPE - API REST com CRUD

API REST desenvolvida com FastAPI seguindo padrão MVC e boas práticas de desenvolvimento.

## 🚀 Funcionalidades

- **CRUD de Clientes**: Gerenciamento clientes
- **CRUD de Produtos**: Controle de produtos
- **CRUD de Pedidos**: Controle de pedidos

## 🏗️ Arquitetura

O projeto segue uma arquitetura em camadas baseada no padrão MVC:

```
app/
├── api/              # Camada de apresentação (Controllers/Routes)
│   └── v1/           # Versionamento da API
├── models/           # Modelos de dados (ORM)
├── schemas/          # Schemas Pydantic (validação)
├── services/         # Lógica de negócio
├── repositories/     # Acesso aos dados (Data Access Layer)
└── core/             # Configurações e utilidades
```

### Fluxo de Requisição

```
Request → Router (API) → Service (Business Logic) → Repository (Data Access) → Database
                ↓
            Schema (Validation)
```

> 📐 **Documentação Arquitetural Completa**: Consulte o [Modelo C4](docs/c4-model.md) para diagramas detalhados de contexto, contêineres, componentes e fluxos de dados.

## 📋 Padrões e Design Patterns

- **Repository Pattern**: Abstração da camada de dados
- **Service Layer**: Lógica de negócio isolada
- **Dependency Injection**: Injeção de dependências com FastAPI
- **DTO Pattern**: Schemas Pydantic para validação
- **Base Repository**: Operações CRUD genéricas

## 🛠️ Tecnologias

- **FastAPI**: Framework web moderno e rápido
- **SQLAlchemy 2.0**: ORM async para banco de dados
- **SQLite**: Banco de dados local
- **Pydantic**: Validação de dados
- **Alembic**: Migrações de banco de dados
- **uv**: Gerenciador de pacotes Python

## 📦 Instalação

### Pré-requisitos

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (gerenciador de pacotes Python)

### Setup Completo (Passo a Passo)

1. **Clone o repositório**:
```bash
git clone <repository-url>
cd fastapi-xpe
```

2. **Configure o ambiente virtual com uv** (automático):
```bash
# O uv cria automaticamente o virtualenv na primeira vez
uv sync
```

3. **Crie a estrutura do banco de dados**:
```bash
# Gera a primeira migração baseada nos models
uv run alembic revision --autogenerate -m "Initial migration"

# Aplica as migrações no banco de dados
uv run alembic upgrade head
```

4. **Inicie o servidor de desenvolvimento**:
```bash
uv run fastapi dev app/main.py
```

A API estará disponível em `http://localhost:8000`

## 🐳 Docker

### Executar com Docker Compose (Recomendado)

#### Ambiente de Desenvolvimento (com Hot Reload)

```bash
# Iniciar em modo desenvolvimento
docker compose -f docker-compose.dev.yaml up

# Em modo detached
docker compose -f docker-compose.dev.yaml up -d

# Ver logs em tempo real
docker compose -f docker-compose.dev.yal logs -f api
```

### Acessar a Aplicação

Após iniciar com Docker, acesse:

- **API**: http://localhost:8000
- **Documentação Interativa (Swagger)**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 📚 Documentação da API

- **Swagger UI**: http://localhost:8000/docs

## 🔍 Endpoints Principais

### Clientes
- `GET /api/v1/clientes` - Listar clientes
- `GET /api/v1/clientes/{id}` - Buscar cliente
- `POST /api/v1/clientes` - Criar cliente
- `PUT /api/v1/clientes/{id}` - Atualizar cliente
- `DELETE /api/v1/clientes/{id}` - Deletar cliente

### Produtos
- `GET /api/v1/produtos` - Listar produtos
- `GET /api/v1/produtos/{id}` - Buscar produto
- `POST /api/v1/produtos` - Criar produto
- `PUT /api/v1/produtos/{id}` - Atualizar produto
- `DELETE /api/v1/produtos/{id}` - Deletar produto

### Pedidos
- `GET /api/v1/pedidos` - Listar pedidos
- `GET /api/v1/pedidos/{id}` - Buscar pedido
- `POST /api/v1/pedidos` - Criar pedido
- `PUT /api/v1/pedidos/{id}` - Atualizar pedido
- `DELETE /api/v1/pedidos/{id}` - Deletar pedido

## 📝 Estrutura de Dados

### Cliente
```json
{
  "nome": "João Silva",
  "email": "joao@example.com",
  "telefone": "(11) 99999-9999",
  "cpf": "123.456.789-00",
  "endereco": "Rua Exemplo, 123"
}
```

### Produto
```json
{
  "nome": "Notebook",
  "descricao": "Notebook Dell Inspiron",
  "preco": 3500.00,
  "estoque": 10,
  "sku": "DELL-INSP-001"
}
```

### Pedido
```json
{
  "cliente_id": 1,
  "produto_id": 1,
  "quantidade": 2
}
```

## 📄 Licença

Este projeto está sob a licença MIT.