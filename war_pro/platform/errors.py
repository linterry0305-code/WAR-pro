class ContractError(Exception):
    """Raised when an approved module contract cannot be satisfied."""


class ValidationError(ContractError):
    """Raised when a concrete contract input is invalid."""


class NotFoundError(ContractError):
    """Raised when a requested governed record is unavailable."""
