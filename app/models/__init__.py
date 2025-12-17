"""Modelos de banco de dados."""
from app.models.cliente import Cliente
from app.models.pedido import Pedido
from app.models.produto import Produto

__all__ = ["Cliente", "Produto", "Pedido"]
