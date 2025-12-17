"""Configurações da aplicação."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Aplicação
    APP_NAME: str = "FastAPI XPE"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "API REST com CRUD de Clientes, Produtos e Pedidos"
    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    API_V1_PREFIX: str = "/api/v1"
    
    # Banco de dados
    DATABASE_URL: str = "sqlite+aiosqlite:///./database.db"
    TEST_DATABASE_URL: str = "sqlite+aiosqlite:///./test_database.db"

    # Segurança
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:8000"]

    # Paginação
    DEFAULT_PAGE_SIZE: int = 10
    MAX_PAGE_SIZE: int = 100


settings = Settings()
