"""Produto business logic service."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.models.produto import Produto
from app.repositories.produto_repository import ProdutoRepository
from app.schemas.produto import ProdutoCreate, ProdutoUpdate


class ProdutoService:
    """Service for Produto business logic."""

    def __init__(self, db: AsyncSession):
        self.repository = ProdutoRepository(db)

    async def get_produto(self, produto_id: int) -> Produto:
        """Get produto by ID."""
        produto = await self.repository.get_by_id(produto_id)
        if not produto:
            raise NotFoundException("Produto", produto_id)
        return produto

    async def list_produtos(self, skip: int = 0, limit: int = 100) -> list[Produto]:
        """List all produtos with pagination."""
        return await self.repository.get_all(skip=skip, limit=limit)

    async def search_produtos(
        self, name: str, skip: int = 0, limit: int = 100
    ) -> list[Produto]:
        """Search produtos by name."""
        return await self.repository.search_by_name(name, skip=skip, limit=limit)

    async def create_produto(self, produto_in: ProdutoCreate) -> Produto:
        """Create a new produto."""
        # Check if SKU already exists
        existing_produto = await self.repository.get_by_sku(produto_in.sku)
        if existing_produto:
            raise AlreadyExistsException("Produto", "sku", produto_in.sku)

        return await self.repository.create(produto_in.model_dump())

    async def update_produto(
        self, produto_id: int, produto_in: ProdutoUpdate
    ) -> Produto:
        """Update an existing produto."""
        produto = await self.get_produto(produto_id)

        return await self.repository.update(
            produto, produto_in.model_dump(exclude_unset=True)
        )

    async def delete_produto(self, produto_id: int) -> None:
        """Delete a produto."""
        produto = await self.get_produto(produto_id)
        await self.repository.delete(produto)
