"""Repositório de Produto para operações no banco de dados."""
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.produto import Produto
from app.repositories.base_repository import BaseRepository


class ProdutoRepository(BaseRepository[Produto]):
    """Repositório de operações para Produto."""

    def __init__(self, db: AsyncSession):
        super().__init__(Produto, db)

    async def get_by_sku(self, sku: str) -> Produto | None:
        """Busca produto por SKU."""
        result = await self.db.execute(select(Produto).where(Produto.sku == sku))
        return result.scalar_one_or_none()

    async def search_by_name(
        self, name: str, skip: int = 0, limit: int = 100
    ) -> list[Produto]:
        """Busca produtos por nome (insensível a maiúsculas/minúsculas)."""
        result = await self.db.execute(
            select(Produto)
            .where(Produto.nome.ilike(f"%{name}%"))
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def count(self) -> int:
        """Retorna o número total de produtos."""
        result = await self.db.execute(select(func.count(Produto.id)))
        return result.scalar_one()

    async def get_all_without_pagination(self) -> list[Produto]:
        """Busca todos os produtos sem paginação."""
        result = await self.db.execute(select(Produto))
        return list(result.scalars().all())

    async def get_by_name(self, nome: str) -> list[Produto]:
        """Busca produtos por nome (busca parcial, case-insensitive) sem paginação."""
        result = await self.db.execute(
            select(Produto).where(Produto.nome.ilike(f"%{nome}%"))
        )
        return list(result.scalars().all())
