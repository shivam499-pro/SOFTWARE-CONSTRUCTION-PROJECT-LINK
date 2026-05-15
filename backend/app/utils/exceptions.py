class APIError(Exception):
    """Base API error class."""
    def __init__(self, message, status_code=400):
        self.message = message
        self.status_code = status_code


class ValidationError(APIError):
    """Validation error."""
    def __init__(self, message):
        super().__init__(message, 400)


class AuthenticationError(APIError):
    """Authentication error."""
    def __init__(self, message="Authentication required"):
        super().__init__(message, 401)


class AuthorizationError(APIError):
    """Authorization error."""
    def __init__(self, message="Insufficient permissions"):
        super().__init__(message, 403)


class NotFoundError(APIError):
    """Not found error."""
    def __init__(self, message="Resource not found"):
        super().__init__(message, 404)