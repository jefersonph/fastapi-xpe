"""Serviço de lógica de negócio para Pedido."""
from datetime import datetime
from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException, ValidationException
from app.models.pedido import Pedido, StatusPedido
from app.repositories.pedido_repository import PedidoRepository
from app.repositories.produto_repository import ProdutoRepository
from app.schemas.pedido import PedidoCreate, PedidoUpdate


class PedidoService:
    """Serviço de lógica de negócio para Pedido."""

    def __init__(self, db: AsyncSession):
        self.repository = PedidoRepository(db)
        self.produto_repository = ProdutoRepository(db)

    async def get_pedido(self, pedido_id: int) -> Pedido:
        """Busca pedido por ID."""
        pedido = await self.repository.get_by_id(pedido_id)
        if not pedido:
            raise NotFoundException("Pedido", pedido_id)
        return pedido

    async def list_pedidos(self, skip: int = 0, limit: int = 100) -> list[Pedido]:
        """Lista todos os pedidos com paginação."""
        return await self.repository.get_all(skip=skip, limit=limit)

    async def list_pedidos_by_cliente(
        self, cliente_id: int, skip: int = 0, limit: int = 100
    ) -> list[Pedido]:
        """Lista pedidos de um cliente específico."""
        return await self.repository.get_by_cliente(cliente_id, skip=skip, limit=limit)

    async def create_pedido(self, pedido_in: PedidoCreate) -> Pedido:
        """Cria um novo pedido."""
        # Busca produto para verificar existência e obter preço
        produto = await self.produto_repository.get_by_id(pedido_in.produto_id)
        if not produto:
            raise NotFoundException("Produto", pedido_in.produto_id)

        # Verifica disponibilidade em estoque
        if produto.estoque < pedido_in.quantidade:
            raise ValidationException(
                f"Estoque insuficiente. Disponível: {produto.estoque}"
            )

        # Calcula total
        preco_unitario = Decimal(str(produto.preco))
        total = preco_unitario * pedido_in.quantidade

        # Gera número único do pedido
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        numero = f"PED-{timestamp}"

        # Cria pedido
        pedido_data = {
            **pedido_in.model_dump(),
            "numero": numero,
            "preco_unitario": preco_unitario,
            "total": total,
            "status": StatusPedido.PENDENTE,
        }

        pedido = await self.repository.create(pedido_data)

        # Atualiza estoque do produto
        produto.estoque -= pedido_in.quantidade

        return pedido

    async def update_pedido(self, pedido_id: int, pedido_in: PedidoUpdate) -> Pedido:
        """Atualiza um pedido existente."""
        pedido = await self.get_pedido(pedido_id)

        # Se quantidade está sendo atualizada, recalcula total
        if pedido_in.quantidade and pedido_in.quantidade != pedido.quantidade:
            quantidade_diff = pedido_in.quantidade - pedido.quantidade

            # Verifica disponibilidade em estoque para aumento
            if quantidade_diff > 0:
                produto = await self.produto_repository.get_by_id(pedido.produto_id)
                if not produto or produto.estoque < quantidade_diff:
                    raise ValidationException("Estoque insuficiente para o aumento")

                produto.estoque -= quantidade_diff
            else:
                # Retorna estoque para diminuição
                produto = await self.produto_repository.get_by_id(pedido.produto_id)
                if produto:
                    produto.estoque += abs(quantidade_diff)

            # Recalcula total
            total = pedido.preco_unitario * pedido_in.quantidade
            update_data = {
                **pedido_in.model_dump(exclude_unset=True),
                "total": total,
            }
        else:
            update_data = pedido_in.model_dump(exclude_unset=True)

        return await self.repository.update(pedido, update_data)

    async def delete_pedido(self, pedido_id: int) -> None:
        """Deleta um pedido e devolve estoque."""
        pedido = await self.get_pedido(pedido_id)

        # Devolve estoque
        produto = await self.produto_repository.get_by_id(pedido.produto_id)
        if produto:
            produto.estoque += pedido.quantidade

        await self.repository.delete(pedido)

    async def count_pedidos(self) -> int:
        """Retorna o número total de pedidos."""
        return await self.repository.count()

    async def get_all_pedidos(self) -> list[Pedido]:
        """Retorna todos os pedidos sem paginação."""
        return await self.repository.get_all_without_pagination()

    async def search_by_cliente(self, cliente_id: int) -> list[Pedido]:
        """Busca todos os pedidos de um cliente sem paginação."""
        return await self.repository.get_by_cliente_without_pagination(cliente_id)

    async def search_by_status(self, status: StatusPedido) -> list[Pedido]:
        """Busca pedidos por status sem paginação."""
        return await self.repository.get_by_status_without_pagination(status)
