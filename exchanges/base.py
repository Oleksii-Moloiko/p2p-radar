from __future__ import annotations

import asyncio
from typing import Any

import httpx

from core.config import settings
from core.logger import logger
from exchanges.exceptions import (
    APIError,
    NetworkError,
    NotFoundError,
    RequestTimeout,
    ServerError,
)


class BaseClient:
    """Базовий асинхронний HTTP-клієнт для роботи з API бірж."""

    DEFAULT_HEADERS: dict[str, str] = {
        "User-Agent": "P2P-Radar/1.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    def __init__(
        self,
        base_url: str,
        headers: dict[str, str] | None = None,
        timeout: int | None = None,
        retries: int = 3,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.retries = retries

        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=timeout if timeout is not None else settings.TIMEOUT,
            headers=self.DEFAULT_HEADERS | (headers or {}),
        )

    async def close(self) -> None:
        """Закрити HTTP-клієнт."""
        await self.client.aclose()

    async def get(
        self,
        url: str,
        params: dict[str, Any] | None = None,
    ) -> Any:
        return await self._request("GET", url, params=params)

    async def post(
        self,
        url: str,
        json: dict[str, Any] | None = None,
    ) -> Any:
        return await self._request("POST", url, json=json)

    async def put(
        self,
        url: str,
        json: dict[str, Any] | None = None,
    ) -> Any:
        return await self._request("PUT", url, json=json)

    async def delete(
        self,
        url: str,
    ) -> Any:
        return await self._request("DELETE", url)

    async def _request(
        self,
        method: str,
        url: str,
        **kwargs: Any,
    ) -> Any:
        """Виконати HTTP-запит із retry та логуванням."""

        for attempt in range(1, self.retries + 1):
            try:
                logger.info(f"{method} {url} (attempt {attempt}/{self.retries})")

                response = await self.client.request(
                    method,
                    url,
                    **kwargs,
                )

                response.raise_for_status()

                logger.success(f"{method} {url} -> {response.status_code}")

                return response.json()

            except httpx.TimeoutException as e:
                logger.warning(f"Timeout ({attempt}/{self.retries}) -> {method} {url}")

                if attempt == self.retries:
                    raise RequestTimeout() from e

            except httpx.NetworkError as e:
                logger.warning(f"Network error ({attempt}/{self.retries}) -> {e}")

                if attempt == self.retries:
                    raise NetworkError() from e

            except httpx.HTTPStatusError as e:
                status = e.response.status_code

                if status == 404:
                    logger.error(f"404 Not Found -> {url}")
                    raise NotFoundError() from e

                if status >= 500:
                    logger.warning(f"Server error ({attempt}/{self.retries})")

                    if attempt == self.retries:
                        raise ServerError() from e

                    await asyncio.sleep(1)
                    continue

                logger.error(f"HTTP {status} -> {url}")
                raise APIError() from e

            if attempt < self.retries:
                await asyncio.sleep(1)

        raise RuntimeError("Maximum retry attempts exceeded")
