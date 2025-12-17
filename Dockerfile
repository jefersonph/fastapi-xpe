# Stage 1: Build
FROM python:3.13-slim AS builder

# Instalar uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Configurar diretório de trabalho
WORKDIR /app

# Copiar apenas arquivos de dependências primeiro (melhor cache)
COPY pyproject.toml uv.lock ./

# Instalar dependências em um ambiente virtual isolado
RUN uv sync --frozen --no-cache --no-dev

# Stage 2: Runtime
FROM python:3.13-slim

# Instalar dependências do sistema necessárias
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Criar usuário não-root para segurança
RUN useradd -m -u 1000 appuser

# Configurar diretório de trabalho
WORKDIR /app

# Copiar virtual environment do builder
COPY --from=builder /app/.venv /app/.venv

# Copiar código da aplicação
COPY --chown=appuser:appuser app/ /app/app/
COPY --chown=appuser:appuser alembic.ini /app/
COPY --chown=appuser:appuser migrations/ /app/migrations/

# Criar diretório para o banco de dados com permissões corretas
RUN mkdir -p /app/data && chown -R appuser:appuser /app/data

# Variáveis de ambiente
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DATABASE_URL="sqlite+aiosqlite:////app/data/database.db"

# Mudar para usuário não-root
USER appuser

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expor porta
EXPOSE 8000

# Script de inicialização
COPY --chown=appuser:appuser <<'EOF' /app/docker-entrypoint.sh
#!/bin/sh
set -e

echo "Executando migrations do Alembic..."
alembic upgrade head

echo "Iniciando aplicação FastAPI..."
exec fastapi run app/main.py --host 0.0.0.0 --port 8000
EOF

RUN chmod +x /app/docker-entrypoint.sh

# Comando de inicialização
CMD ["/app/docker-entrypoint.sh"]