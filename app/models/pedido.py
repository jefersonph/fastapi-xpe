"""Modelo de banco de dados de Pedido."""
from datetime import datetime
from decimal import Decimal
from enum import Enum as PyEnum
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.cliente import Cliente


class StatusPedido(str, PyEnum):
    """Status do pedido."""

    PENDENTE = "pendente"
    CONFIRMADO = "confirmado"
    EM_PROCESSAMENTO = "em_processamento"
    ENVIADO = "enviado"
    ENTREGUE = "entregue"
    CANCELADO = "cancelado"


class Pedido(Base):
    """Pedido model."""

    __tablename__ = "pedidos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    numero: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    cliente_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("clientes.id", ondelete="CASCADE"), nullable=False
    )
    produto_id: Mapped[int] = mapped_column(Integer, nullable=False)
    quantidade: Mapped[int] = mapped_column(default=1, nullable=False)
    preco_unitario: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[StatusPedido] = mapped_column(
        Enum(StatusPedido, native_enum=False, length=50),
        default=StatusPedido.PENDENTE,
        nullable=False,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    # Relacionamentos
    cliente: Mapped["Cliente"] = relationship("Cliente", back_populates="pedidos")

    def __repr__(self) -> str:
        return f"<Pedido(id={self.id}, numero={self.numero}, status={self.status})>"
