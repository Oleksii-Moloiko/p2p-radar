from core.logger import logger
from exchanges.base import BaseClient
from exchanges.exceptions import APIError


class BinanceClient(BaseClient):
    BASE_URL = "https://api.binance.com"

    def __init__(self) -> None:
        super().__init__(base_url=self.BASE_URL)

    async def ping(self) -> bool:
        await self.get("/api/v3/ping")
        return True

    async def connect(self) -> bool:
        logger.info("Connecting to Binance...")

        try:
            await self.ping()
            logger.success("Connected to Binance")
            return True

        except APIError:
            logger.error("Connection failed")
            return False
