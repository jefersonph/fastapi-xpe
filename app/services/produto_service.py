"""Serviço de lógica de negócio para Produto."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.models.produto import Produto
from app.repositories.produto_repository import ProdutoRepository
from app.schemas.produto import ProdutoCreate, ProdutoUpdate


class ProdutoService:
    """Serviço de lógica de negócio para Produto."""

    def __init__(self, db: AsyncSession):
        self.repository = ProdutoRepository(db)

    async def get_produto(self, produto_id: int) -> Produto:
        """Busca produto por ID."""
        produto = await self.repository.get_by_id(produto_id)
        if not produto:
            raise NotFoundException("Produto", produto_id)
        return produto

    async def list_produtos(self, skip: int = 0, limit: int = 100) -> list[Produto]:
        """Lista todos os produtos com paginação."""
        return await self.repository.get_all(skip=skip, limit=limit)

    async def search_produtos(
        self, name: str, skip: int = 0, limit: int = 100
    ) -> list[Produto]:
        """Busca produtos por nome."""
        return await self.repository.search_by_name(name, skip=skip, limit=limit)

    async def create_produto(self, produto_in: ProdutoCreate) -> Produto:
        """Cria um novo produto."""
        # Verifica se SKU já existe
        existing_produto = await self.repository.get_by_sku(produto_in.sku)
        if existing_produto:
            raise AlreadyExistsException("Produto", "sku", produto_in.sku)

        return await self.repository.create(produto_in.model_dump())

    async def update_produto(
        self, produto_id: int, produto_in: ProdutoUpdate
    ) -> Produto:
        """Atualiza um produto existente."""
        produto = await self.get_produto(produto_id)

        return await self.repository.update(
            produto, produto_in.model_dump(exclude_unset=True)
        )

    async def delete_produto(self, produto_id: int) -> None:
        """Deleta um produto."""
        produto = await self.get_produto(produto_id)
        await self.repository.delete(produto)

    async def count_produtos(self) -> int:
        """Retorna o número total de produtos."""
        return await self.repository.count()

    async def get_all_produtos(self) -> list[Produto]:
        """Retorna todos os produtos sem paginação."""
        return await self.repository.get_all_without_pagination()

    async def search_by_name(self, nome: str) -> list[Produto]:
        """Busca produtos por nome sem paginação."""
        return await self.repository.get_by_name(nome)
