"""Camada de lógica de negócio - serviços."""
from app.services.cliente_service import ClienteService
from app.services.pedido_service import PedidoService
from app.services.produto_service import ProdutoService

__all__ = ["ClienteService", "ProdutoService", "PedidoService"]
