"""Exceções personalizadas da aplicação."""


class BaseAppException(Exception):
    """Exceção base para todas as exceções da aplicação."""

    def __init__(self, message: str = "Ocorreu um erro"):
        self.message = message
        super().__init__(self.message)


class NotFoundException(BaseAppException):
    """Exceção lançada quando um recurso não é encontrado."""

    def __init__(self, resource: str, identifier: str | int):
        self.message = f"{resource} with identifier '{identifier}' not found"
        super().__init__(self.message)


class AlreadyExistsException(BaseAppException):
    """Exceção lançada ao tentar criar um recurso duplicado."""

    def __init__(self, resource: str, field: str, value: str):
        self.message = f"{resource} with {field} '{value}' already exists"
        super().__init__(self.message)


class ValidationException(BaseAppException):
    """Exceção lançada quando a validação falha."""

    def __init__(self, message: str):
        super().__init__(message)
