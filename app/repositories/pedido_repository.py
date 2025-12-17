"""Pedido repository for database operations."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.pedido import Pedido, StatusPedido
from app.repositories.base_repository import BaseRepository


class PedidoRepository(BaseRepository[Pedido]):
    """Repository for Pedido operations."""

    def __init__(self, db: AsyncSession):
        super().__init__(Pedido, db)

    async def get_by_id(self, id: int) -> Pedido | None:
        """Get pedido by ID with cliente relationship loaded."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.id == id)
        )
        return result.scalar_one_or_none()

    async def get_by_numero(self, numero: str) -> Pedido | None:
        """Get pedido by numero."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.numero == numero)
        )
        return result.scalar_one_or_none()

    async def get_by_cliente(
        self, cliente_id: int, skip: int = 0, limit: int = 100
    ) -> list[Pedido]:
        """Get all pedidos for a cliente."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.cliente_id == cliente_id)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def get_by_status(
        self, status: StatusPedido, skip: int = 0, limit: int = 100
    ) -> list[Pedido]:
        """Get pedidos by status."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.status == status)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())
