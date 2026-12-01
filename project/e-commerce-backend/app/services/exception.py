#SRP - Single Responsibility Principle

class ApplicationError(Exception):
    """Base class for all application errors"""
    pass


class NotFoundError(ApplicationError):
    """Raised when a resource is not found"""
    pass

class ConflictError(ApplicationError):
    """Raised when a conflict occurs"""
    pass

class InsufficientBalanceError(ApplicationError):
    """Raised when a user has insufficient balance"""
    pass

class InvalidOperationError(ApplicationError):
    """
    Raised when an invalid operation is performed
    eg; Attempt to delete a paid order
    """
    pass

