"""Custom exceptions for Naipy."""


class NaipyException(Exception):
    """Base exception for Naipy library."""

    pass


class HTTPException(NaipyException):
    """Raised when HTTP request fails."""

    def __init__(self, status_code: int, message: str = "") -> None:
        self.status_code = status_code
        self.message = message or f"HTTP Error {status_code}"
        super().__init__(self.message)


class AuthenticationError(NaipyException):
    """Raised when authentication fails (401)."""

    pass


class PermissionError(NaipyException):
    """Raised when permission is denied (403)."""

    pass


class NotFoundError(NaipyException):
    """Raised when resource is not found (404)."""

    pass


class RateLimitError(NaipyException):
    """Raised when rate limit is exceeded (429)."""

    pass


class ServerError(NaipyException):
    """Raised when server error occurs (500+)."""

    pass


class ValidationError(NaipyException):
    """Raised when input validation fails."""

    pass


def raise_for_status(status_code: int, message: str = "") -> None:
    """Raise appropriate exception based on HTTP status code."""
    if status_code == 200:
        return
    elif status_code == 401:
        raise AuthenticationError(f"Authentication failed: {message}")
    elif status_code == 403:
        raise PermissionError(f"Permission denied: {message}")
    elif status_code == 404:
        raise NotFoundError(f"Resource not found: {message}")
    elif status_code == 429:
        raise RateLimitError(f"Rate limit exceeded: {message}")
    elif 500 <= status_code < 600:
        raise ServerError(f"Server error ({status_code}): {message}")
    else:
        raise HTTPException(status_code, message)
