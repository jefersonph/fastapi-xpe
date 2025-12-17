"""Rotas da API v1."""
from fastapi import APIRouter

from app.api.v1 import clientes, pedidos, produtos

router = APIRouter()

router.include_router(clientes.router, prefix="/clientes", tags=["clientes"])
router.include_router(produtos.router, prefix="/produtos", tags=["produtos"])
router.include_router(pedidos.router, prefix="/pedidos", tags=["pedidos"])
