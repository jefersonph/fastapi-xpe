"""Produto schemas for request/response validation."""
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProdutoBase(BaseModel):
    """Base schema for Produto."""

    nome: str = Field(..., min_length=1, max_length=255)
    descricao: str | None = None
    preco: Decimal = Field(..., gt=0, decimal_places=2)
    estoque: int = Field(default=0, ge=0)
    sku: str = Field(..., min_length=1, max_length=50)


class ProdutoCreate(ProdutoBase):
    """Schema for creating a Produto."""

    pass


class ProdutoUpdate(BaseModel):
    """Schema for updating a Produto."""

    nome: str | None = Field(None, min_length=1, max_length=255)
    descricao: str | None = None
    preco: Decimal | None = Field(None, gt=0, decimal_places=2)
    estoque: int | None = Field(None, ge=0)


class ProdutoRead(ProdutoBase):
    """Schema for reading a Produto."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
