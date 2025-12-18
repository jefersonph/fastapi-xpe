"""Endpoints da API de Pedido."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.exceptions import NotFoundException, ValidationException
from app.models.pedido import StatusPedido
from app.schemas.pedido import PedidoCreate, PedidoRead, PedidoUpdate
from app.services.pedido_service import PedidoService

router = APIRouter()


@router.get("/", response_model=list[PedidoRead])
async def list_pedidos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    cliente_id: int | None = Query(None, description="Filter by cliente ID"),
    db: AsyncSession = Depends(get_db),
):
    """Lista todos os pedidos com paginação e filtro opcional de cliente."""
    service = PedidoService(db)
    if cliente_id:
        return await service.list_pedidos_by_cliente(cliente_id, skip=skip, limit=limit)
    return await service.list_pedidos(skip=skip, limit=limit)


@router.get("/count", response_model=dict[str, int])
async def count_pedidos(db: AsyncSession = Depends(get_db)):
    """Retorna o número total de pedidos cadastrados."""
    service = PedidoService(db)
    total = await service.count_pedidos()
    return {"total": total}


@router.get("/all", response_model=list[PedidoRead])
async def get_all_pedidos(db: AsyncSession = Depends(get_db)):
    """Retorna todos os pedidos sem paginação."""
    service = PedidoService(db)
    return await service.get_all_pedidos()


@router.get("/search/cliente/{cliente_id}", response_model=list[PedidoRead])
async def search_pedidos_by_cliente(
    cliente_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Busca todos os pedidos de um cliente específico sem paginação."""
    service = PedidoService(db)
    return await service.search_by_cliente(cliente_id)


@router.get("/search/status/{status}", response_model=list[PedidoRead])
async def search_pedidos_by_status(
    status: StatusPedido,
    db: AsyncSession = Depends(get_db),
):
    """Busca pedidos por status sem paginação."""
    service = PedidoService(db)
    return await service.search_by_status(status)


@router.get("/{pedido_id}", response_model=PedidoRead)
async def get_pedido(pedido_id: int, db: AsyncSession = Depends(get_db)):
    """Busca um pedido específico por ID."""
    service = PedidoService(db)
    try:
        return await service.get_pedido(pedido_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.post("/", response_model=PedidoRead, status_code=status.HTTP_201_CREATED)
async def create_pedido(pedido_in: PedidoCreate, db: AsyncSession = Depends(get_db)):
    """Cria um novo pedido."""
    service = PedidoService(db)
    try:
        return await service.create_pedido(pedido_in)
    except (NotFoundException, ValidationException) as e:
        status_code = (
            status.HTTP_404_NOT_FOUND
            if isinstance(e, NotFoundException)
            else status.HTTP_400_BAD_REQUEST
        )
        raise HTTPException(status_code=status_code, detail=e.message)


@router.put("/{pedido_id}", response_model=PedidoRead)
async def update_pedido(
    pedido_id: int, pedido_in: PedidoUpdate, db: AsyncSession = Depends(get_db)
):
    """Atualiza um pedido existente."""
    service = PedidoService(db)
    try:
        return await service.update_pedido(pedido_id, pedido_in)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except ValidationException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=e.message)


@router.delete("/{pedido_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_pedido(pedido_id: int, db: AsyncSession = Depends(get_db)):
    """Deleta um pedido."""
    service = PedidoService(db)
    try:
        await service.delete_pedido(pedido_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
