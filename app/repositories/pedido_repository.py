"""Repositório de Pedido para operações no banco de dados."""
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.pedido import Pedido, StatusPedido
from app.repositories.base_repository import BaseRepository


class PedidoRepository(BaseRepository[Pedido]):
    """Repositório de operações para Pedido."""

    def __init__(self, db: AsyncSession):
        super().__init__(Pedido, db)

    async def get_by_id(self, id: int) -> Pedido | None:
        """Busca pedido por ID com relacionamento de cliente carregado."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.id == id)
        )
        return result.scalar_one_or_none()

    async def get_by_numero(self, numero: str) -> Pedido | None:
        """Busca pedido por número."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.numero == numero)
        )
        return result.scalar_one_or_none()

    async def get_by_cliente(
        self, cliente_id: int, skip: int = 0, limit: int = 100
    ) -> list[Pedido]:
        """Busca todos os pedidos de um cliente."""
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
        """Busca pedidos por status."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.status == status)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def count(self) -> int:
        """Retorna o número total de pedidos."""
        result = await self.db.execute(select(func.count(Pedido.id)))
        return result.scalar_one()

    async def get_all_without_pagination(self) -> list[Pedido]:
        """Busca todos os pedidos sem paginação."""
        result = await self.db.execute(
            select(Pedido).options(selectinload(Pedido.cliente))
        )
        return list(result.scalars().all())

    async def get_by_cliente_without_pagination(self, cliente_id: int) -> list[Pedido]:
        """Busca todos os pedidos de um cliente sem paginação."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.cliente_id == cliente_id)
        )
        return list(result.scalars().all())

    async def get_by_status_without_pagination(self, status: StatusPedido) -> list[Pedido]:
        """Busca pedidos por status sem paginação."""
        result = await self.db.execute(
            select(Pedido)
            .options(selectinload(Pedido.cliente))
            .where(Pedido.status == status)
        )
        return list(result.scalars().all())
