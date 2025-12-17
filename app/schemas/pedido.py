"""Schemas de Pedido para validação de requisição/resposta."""
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.pedido import StatusPedido


class PedidoBase(BaseModel):
    """Schema base para Pedido."""

    cliente_id: int = Field(..., gt=0)
    produto_id: int = Field(..., gt=0)
    quantidade: int = Field(default=1, gt=0)


class PedidoCreate(PedidoBase):
    """Schema para criar um Pedido."""

    pass


class PedidoUpdate(BaseModel):
    """Schema para atualizar um Pedido."""

    quantidade: int | None = Field(None, gt=0)
    status: StatusPedido | None = None


class PedidoRead(BaseModel):
    """Schema para ler um Pedido."""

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
