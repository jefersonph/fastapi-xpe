"""Schemas de Cliente para validação de requisição/resposta."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClienteBase(BaseModel):
    """Schema base para Cliente."""

    nome: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    telefone: str | None = Field(None, max_length=20)
    cpf: str = Field(..., pattern=r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
    endereco: str | None = Field(None, max_length=500)


class ClienteCreate(ClienteBase):
    """Schema para criar um Cliente."""

    pass


class ClienteUpdate(BaseModel):
    """Schema para atualizar um Cliente."""

    nome: str | None = Field(None, min_length=1, max_length=255)
    email: EmailStr | None = None
    telefone: str | None = Field(None, max_length=20)
    endereco: str | None = Field(None, max_length=500)


class ClienteRead(ClienteBase):
    """Schema para ler um Cliente."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
