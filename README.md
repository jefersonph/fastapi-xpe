# FastAPI XPE - API REST com CRUD

API REST desenvolvida com FastAPI seguindo padrão MVC e boas práticas de desenvolvimento.

## 🚀 Funcionalidades

- **CRUD de Clientes**: Gerenciamento completo de clientes
- **CRUD de Produtos**: Controle de produtos com gestão de estoque
- **CRUD de Pedidos**: Sistema de pedidos com controle de estoque automático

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
- uv (gerenciador de pacotes)

### Setup

1. Clone o repositório:
```bash
git clone <repository-url>
cd fastapi-xpe
```

2. Instale as dependências:
```bash
source .venv/bin/activate
uv sync
```

3. Configure as variáveis de ambiente (opcional):
```bash
cp .env.example .env
# Edite o arquivo .env se necessário (o SQLite já vem configurado por padrão)
```

4. Crie a primeira migração:
```bash
uv run alembic revision --autogenerate -m "Initial migration"
```

5. Execute as migrações:
```bash
uv run alembic upgrade head
```

6. Inicie o servidor de desenvolvimento:
```bash
uv run fastapi dev app/main.py
```

A API estará disponível em `http://localhost:8000`

## 📚 Documentação da API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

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

## 🧪 Testes

```bash
uv run pytest
```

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

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT.
