"""Endpoints da API de Produto."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.schemas.produto import ProdutoCreate, ProdutoRead, ProdutoUpdate
from app.services.produto_service import ProdutoService

router = APIRouter()


@router.get("/", response_model=list[ProdutoRead])
async def list_produtos(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    search: str | None = Query(None, description="Search by product name"),
    db: AsyncSession = Depends(get_db),
):
    """Lista todos os produtos com paginação e busca opcional."""
    service = ProdutoService(db)
    if search:
        return await service.search_produtos(search, skip=skip, limit=limit)
    return await service.list_produtos(skip=skip, limit=limit)


@router.get("/{produto_id}", response_model=ProdutoRead)
async def get_produto(produto_id: int, db: AsyncSession = Depends(get_db)):
    """Busca um produto específico por ID."""
    service = ProdutoService(db)
    try:
        return await service.get_produto(produto_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.post("/", response_model=ProdutoRead, status_code=status.HTTP_201_CREATED)
async def create_produto(
    produto_in: ProdutoCreate, db: AsyncSession = Depends(get_db)
):
    """Cria um novo produto."""
    service = ProdutoService(db)
    try:
        return await service.create_produto(produto_in)
    except AlreadyExistsException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=e.message)


@router.put("/{produto_id}", response_model=ProdutoRead)
async def update_produto(
    produto_id: int, produto_in: ProdutoUpdate, db: AsyncSession = Depends(get_db)
):
    """Atualiza um produto existente."""
    service = ProdutoService(db)
    try:
        return await service.update_produto(produto_id, produto_in)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_produto(produto_id: int, db: AsyncSession = Depends(get_db)):
    """Deleta um produto."""
    service = ProdutoService(db)
    try:
        await service.delete_produto(produto_id)
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=e.message)


@router.get("/count", response_model=dict[str, int])
async def count_produtos(db: AsyncSession = Depends(get_db)):
    """Retorna o número total de produtos cadastrados."""
    service = ProdutoService(db)
    total = await service.count_produtos()
    return {"total": total}


@router.get("/all", response_model=list[ProdutoRead])
async def get_all_produtos(db: AsyncSession = Depends(get_db)):
    """Retorna todos os produtos sem paginação."""
    service = ProdutoService(db)
    return await service.get_all_produtos()


@router.get("/search/name", response_model=list[ProdutoRead])
async def search_produtos_by_name(
    nome: str = Query(..., min_length=1, description="Nome do produto para busca"),
    db: AsyncSession = Depends(get_db),
):
    """Busca produtos por nome (busca parcial, case-insensitive) sem paginação."""
    service = ProdutoService(db)
    return await service.search_by_name(nome)
