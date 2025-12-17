"""Pedido schemas for request/response validation."""
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.pedido import StatusPedido


class PedidoBase(BaseModel):
    """Base schema for Pedido."""

    cliente_id: int = Field(..., gt=0)
    produto_id: int = Field(..., gt=0)
    quantidade: int = Field(default=1, gt=0)


class PedidoCreate(PedidoBase):
    """Schema for creating a Pedido."""

    pass


class PedidoUpdate(BaseModel):
    """Schema for updating a Pedido."""

    quantidade: int | None = Field(None, gt=0)
    status: StatusPedido | None = None


class PedidoRead(BaseModel):
    """Schema for reading a Pedido."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    numero: str
    cliente_id: int
    produto_id: int
    quantidade: int
    preco_unitario: Decimal
    total: Decimal
    status: StatusPedido
    created_at: datetime
    updated_at: datetime
