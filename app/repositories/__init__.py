"""Camada de acesso a dados - repositórios."""
from app.repositories.cliente_repository import ClienteRepository
from app.repositories.pedido_repository import PedidoRepository
from app.repositories.produto_repository import ProdutoRepository

__all__ = ["ClienteRepository", "ProdutoRepository", "PedidoRepository"]
