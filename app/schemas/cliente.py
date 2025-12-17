"""Cliente schemas for request/response validation."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClienteBase(BaseModel):
    """Base schema for Cliente."""

    nome: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    telefone: str | None = Field(None, max_length=20)
    cpf: str = Field(..., pattern=r"^\d{3}\.\d{3}\.\d{3}-\d{2}$")
    endereco: str | None = Field(None, max_length=500)


class ClienteCreate(ClienteBase):
    """Schema for creating a Cliente."""

    pass


class ClienteUpdate(BaseModel):
    """Schema for updating a Cliente."""

    nome: str | None = Field(None, min_length=1, max_length=255)
    email: EmailStr | None = None
    telefone: str | None = Field(None, max_length=20)
    endereco: str | None = Field(None, max_length=500)


class ClienteRead(ClienteBase):
    """Schema for reading a Cliente."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
