"""Custom application exceptions."""


class BaseAppException(Exception):
    """Base exception for all application exceptions."""

    def __init__(self, message: str = "An error occurred"):
        self.message = message
        super().__init__(self.message)


class NotFoundException(BaseAppException):
    """Exception raised when a resource is not found."""

    def __init__(self, resource: str, identifier: str | int):
        self.message = f"{resource} with identifier '{identifier}' not found"
        super().__init__(self.message)


class AlreadyExistsException(BaseAppException):
    """Exception raised when trying to create a duplicate resource."""

    def __init__(self, resource: str, field: str, value: str):
        self.message = f"{resource} with {field} '{value}' already exists"
        super().__init__(self.message)


class ValidationException(BaseAppException):
    """Exception raised when validation fails."""

    def __init__(self, message: str):
        super().__init__(message)
