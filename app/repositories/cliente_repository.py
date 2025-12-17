"""Repositório de Cliente para operações no banco de dados."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cliente import Cliente
from app.repositories.base_repository import BaseRepository


class ClienteRepository(BaseRepository[Cliente]):
    """Repositório de operações para Cliente."""

    def __init__(self, db: AsyncSession):
        super().__init__(Cliente, db)

    async def get_by_email(self, email: str) -> Cliente | None:
        """Busca cliente por email."""
        result = await self.db.execute(
            select(Cliente).where(Cliente.email == email)
        )
        return result.scalar_one_or_none()

    async def get_by_cpf(self, cpf: str) -> Cliente | None:
        """Busca cliente por CPF."""
        result = await self.db.execute(select(Cliente).where(Cliente.cpf == cpf))
        return result.scalar_one_or_none()
