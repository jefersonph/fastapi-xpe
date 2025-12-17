"""Schemas de requisição e resposta."""
from app.schemas.cliente import ClienteCreate, ClienteRead, ClienteUpdate
from app.schemas.pedido import PedidoCreate, PedidoRead, PedidoUpdate
from app.schemas.produto import ProdutoCreate, ProdutoRead, ProdutoUpdate

__all__ = [
    "ClienteCreate",
    "ClienteRead",
    "ClienteUpdate",
    "ProdutoCreate",
    "ProdutoRead",
    "ProdutoUpdate",
    "PedidoCreate",
    "PedidoRead",
    "PedidoUpdate",
]
