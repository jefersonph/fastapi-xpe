"""Cliente repository for database operations."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.cliente import Cliente
from app.repositories.base_repository import BaseRepository


class ClienteRepository(BaseRepository[Cliente]):
    """Repository for Cliente operations."""

    def __init__(self, db: AsyncSession):
        super().__init__(Cliente, db)

    async def get_by_email(self, email: str) -> Cliente | None:
        """Get cliente by email."""
        result = await self.db.execute(
            select(Cliente).where(Cliente.email == email)
        )
        return result.scalar_one_or_none()

    async def get_by_cpf(self, cpf: str) -> Cliente | None:
        """Get cliente by CPF."""
        result = await self.db.execute(select(Cliente).where(Cliente.cpf == cpf))
        return result.scalar_one_or_none()
