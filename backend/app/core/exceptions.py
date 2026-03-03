"""Custom exception hierarchy for MedAssist."""


class MedAssistError(Exception):
    """Base exception for all MedAssist errors."""

    def __init__(self, message: str, code: int, details: dict | None = None):
        self.message = message
        self.code = code
        self.details = details or {}
        super().__init__(message)


class ValidationError(MedAssistError):
    """Input validation failed."""

    def __init__(self, message: str, details: dict | None = None):
        super().__init__(message, code=1000, details=details)


class AuthenticationError(MedAssistError):
    """Authentication failed."""

    def __init__(self, message: str = "Invalid credentials", code: int = 1100):
        super().__init__(message, code=code)


class AuthorizationError(MedAssistError):
    """User not authorized for this resource."""

    def __init__(self, message: str = "Access forbidden"):
        super().__init__(message, code=1200)


class NotFoundError(MedAssistError):
    """Resource not found."""

    def __init__(self, resource: str, resource_id: str):
        super().__init__(f"{resource} not found: {resource_id}", code=1300)


class DatabaseError(MedAssistError):
    """Database operation failed."""

    def __init__(self, message: str, code: int = 1300):
        super().__init__(message, code=code)


class ExternalAPIError(MedAssistError):
    """External API call failed."""

    def __init__(self, service: str, message: str, code: int = 1499):
        super().__init__(f"{service}: {message}", code=code)


class LLMError(MedAssistError):
    """LLM service error."""

    def __init__(self, message: str, code: int = 1500):
        super().__init__(message, code=code)


class RateLimitError(MedAssistError):
    """Rate limit exceeded."""

    def __init__(self, service: str, retry_after: int | None = None):
        details = {"retry_after_seconds": retry_after} if retry_after else {}
        super().__init__(f"Rate limit exceeded for {service}", code=1501, details=details)


class VectorStoreError(MedAssistError):
    """ChromaDB operation failed."""

    def __init__(self, message: str, code: int = 1700):
        super().__init__(message, code=code)
