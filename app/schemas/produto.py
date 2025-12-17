"""Schemas de Produto para validação de requisição/resposta."""
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProdutoBase(BaseModel):
    """Schema base para Produto."""

    nome: str = Field(..., min_length=1, max_length=255)
    descricao: str | None = None
    preco: Decimal = Field(..., gt=0, decimal_places=2)
    estoque: int = Field(default=0, ge=0)
    sku: str = Field(..., min_length=1, max_length=50)


class ProdutoCreate(ProdutoBase):
    """Schema para criar um Produto."""

    pass


class ProdutoUpdate(BaseModel):
    """Schema para atualizar um Produto."""

    nome: str | None = Field(None, min_length=1, max_length=255)
    descricao: str | None = None
    preco: Decimal | None = Field(None, gt=0, decimal_places=2)
    estoque: int | None = Field(None, ge=0)


class ProdutoRead(ProdutoBase):
    """Schema para ler um Produto."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
