"""Cliente business logic service."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.models.cliente import Cliente
from app.repositories.cliente_repository import ClienteRepository
from app.schemas.cliente import ClienteCreate, ClienteUpdate


class ClienteService:
    """Service for Cliente business logic."""

    def __init__(self, db: AsyncSession):
        self.repository = ClienteRepository(db)

    async def get_cliente(self, cliente_id: int) -> Cliente:
        """Get cliente by ID."""
        cliente = await self.repository.get_by_id(cliente_id)
        if not cliente:
            raise NotFoundException("Cliente", cliente_id)
        return cliente

    async def list_clientes(self, skip: int = 0, limit: int = 100) -> list[Cliente]:
        """List all clientes with pagination."""
        return await self.repository.get_all(skip=skip, limit=limit)

    async def create_cliente(self, cliente_in: ClienteCreate) -> Cliente:
        """Create a new cliente."""
        # Check if email already exists
        existing_cliente = await self.repository.get_by_email(cliente_in.email)
        if existing_cliente:
            raise AlreadyExistsException("Cliente", "email", cliente_in.email)

        # Check if CPF already exists
        existing_cliente = await self.repository.get_by_cpf(cliente_in.cpf)
        if existing_cliente:
            raise AlreadyExistsException("Cliente", "cpf", cliente_in.cpf)

        return await self.repository.create(cliente_in.model_dump())

    async def update_cliente(
        self, cliente_id: int, cliente_in: ClienteUpdate
    ) -> Cliente:
        """Update an existing cliente."""
        cliente = await self.get_cliente(cliente_id)

        # Check if email is being changed and if it's already in use
        if cliente_in.email and cliente_in.email != cliente.email:
            existing_cliente = await self.repository.get_by_email(cliente_in.email)
            if existing_cliente:
                raise AlreadyExistsException("Cliente", "email", cliente_in.email)

        return await self.repository.update(
            cliente, cliente_in.model_dump(exclude_unset=True)
        )

    async def delete_cliente(self, cliente_id: int) -> None:
        """Delete a cliente."""
        cliente = await self.get_cliente(cliente_id)
        await self.repository.delete(cliente)
