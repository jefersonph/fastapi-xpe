"""Endpoints da API de Cliente."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.schemas.cliente import ClienteCreate, ClienteRead, ClienteUpdate
from app.services.cliente_service import ClienteService

router = APIRouter()


@router.get("/", response_model=list[ClienteRead])
async def list_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """Lista todos os clientes com paginação."""
    service = ClienteService(db)
    return await service.list_clientes(skip=skip, limit=limit)


@router.get("/count", response_model=dict[str, int])
async def count_clientes(db: AsyncSession = Depends(get_db)):
    """Retorna o número total de clientes cadastrados."""
    service = ClienteService(db)
    total = await service.count_clientes()
    return {"total": total}


@router.get("/all", response_model=list[ClienteRead])
async def get_all_clientes(db: AsyncSession = Depends(get_db)):
    """Retorna todos os clientes sem paginação."""
    service = ClienteService(db)
    return await service.get_all_clientes()


@router.get("/search/name", response_model=list[ClienteRead])
async def search_clientes_by_name(
    nome: str = Query(..., min_length=1, description="Nome do cliente para busca"),
    db: AsyncSession = Depends(get_db),
):
    """Busca clientes por nome (busca parcial, case-insensitive)."""
    service = ClienteService(db)
    return await service.search_by_name(nome)


@router.get("/{cliente_id}", response_model=ClienteRead)
async def get_cliente(cliente_id: int, db: AsyncSession = Depends(get_db)):
    """Busca um cliente específico por ID."""
    service = ClienteService(db)
    try:
        return await service.get_cliente(cliente_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.post("/", response_model=ClienteRead, status_code=status.HTTP_201_CREATED)
async def create_cliente(
    cliente_in: ClienteCreate, db: AsyncSession = Depends(get_db)
):
    """Cria um novo cliente."""
    service = ClienteService(db)
    try:
        return await service.create_cliente(cliente_in)
    except AlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=e.message)


@router.put("/{cliente_id}", response_model=ClienteRead)
async def update_cliente(
    cliente_id: int, cliente_in: ClienteUpdate, db: AsyncSession = Depends(get_db)
):
    """Atualiza um cliente existente."""
    service = ClienteService(db)
    try:
        return await service.update_cliente(cliente_id, cliente_in)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
    except AlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=e.message)


@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_cliente(cliente_id: int, db: AsyncSession = Depends(get_db)):
    """Deleta um cliente."""
    service = ClienteService(db)
    try:
        await service.delete_cliente(cliente_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)
