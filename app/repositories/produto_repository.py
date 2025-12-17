"""Produto repository for database operations."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.produto import Produto
from app.repositories.base_repository import BaseRepository


class ProdutoRepository(BaseRepository[Produto]):
    """Repository for Produto operations."""

    def __init__(self, db: AsyncSession):
        super().__init__(Produto, db)

    async def get_by_sku(self, sku: str) -> Produto | None:
        """Get produto by SKU."""
        result = await self.db.execute(select(Produto).where(Produto.sku == sku))
        return result.scalar_one_or_none()

    async def search_by_name(
        self, name: str, skip: int = 0, limit: int = 100
    ) -> list[Produto]:
        """Search produtos by name (case-insensitive)."""
        result = await self.db.execute(
            select(Produto)
            .where(Produto.nome.ilike(f"%{name}%"))
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())
