"""Serviço de lógica de negócio para Cliente."""
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AlreadyExistsException, NotFoundException
from app.models.cliente import Cliente
from app.repositories.cliente_repository import ClienteRepository
from app.schemas.cliente import ClienteCreate, ClienteUpdate


class ClienteService:
    """Serviço de lógica de negócio para Cliente."""

    def __init__(self, db: AsyncSession):
        self.repository = ClienteRepository(db)

    async def get_cliente(self, cliente_id: int) -> Cliente:
        """Busca cliente por ID."""
        cliente = await self.repository.get_by_id(cliente_id)
        if not cliente:
            raise NotFoundException("Cliente", cliente_id)
        return cliente

    async def list_clientes(self, skip: int = 0, limit: int = 100) -> list[Cliente]:
        """Lista todos os clientes com paginação."""
        return await self.repository.get_all(skip=skip, limit=limit)

    async def create_cliente(self, cliente_in: ClienteCreate) -> Cliente:
        """Cria um novo cliente."""
        # Verifica se email já existe
        existing_cliente = await self.repository.get_by_email(cliente_in.email)
        if existing_cliente:
            raise AlreadyExistsException("Cliente", "email", cliente_in.email)

        # Verifica se CPF já existe
        existing_cliente = await self.repository.get_by_cpf(cliente_in.cpf)
        if existing_cliente:
            raise AlreadyExistsException("Cliente", "cpf", cliente_in.cpf)

        return await self.repository.create(cliente_in.model_dump())

    async def update_cliente(
        self, cliente_id: int, cliente_in: ClienteUpdate
    ) -> Cliente:
        """Atualiza um cliente existente."""
        cliente = await self.get_cliente(cliente_id)

        # Verifica se email está sendo alterado e se já está em uso
        if cliente_in.email and cliente_in.email != cliente.email:
            existing_cliente = await self.repository.get_by_email(cliente_in.email)
            if existing_cliente:
                raise AlreadyExistsException("Cliente", "email", cliente_in.email)

        return await self.repository.update(
            cliente, cliente_in.model_dump(exclude_unset=True)
        )

    async def delete_cliente(self, cliente_id: int) -> None:
        """Deleta um cliente."""
        cliente = await self.get_cliente(cliente_id)
        await self.repository.delete(cliente)

    async def count_clientes(self) -> int:
        """Retorna o número total de clientes."""
        return await self.repository.count()

    async def get_all_clientes(self) -> list[Cliente]:
        """Retorna todos os clientes sem paginação."""
        return await self.repository.get_all_without_pagination()

    async def search_by_name(self, nome: str) -> list[Cliente]:
        """Busca clientes por nome."""
        return await self.repository.get_by_name(nome)
