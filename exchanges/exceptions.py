class APIError(Exception):
    """Базовий виняток API."""


class NetworkError(APIError):
    """Помилка мережі."""


class RequestTimeout(APIError):
    """Перевищено час очікування."""


class ServerError(APIError):
    """Помилка сервера."""


class NotFoundError(APIError):
    """Ресурс не знайдено."""
