import sys
from pathlib import Path

from loguru import logger

from core.config import settings

# Створюємо директорію для логів
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Видаляємо стандартний логер
logger.remove()

# Логування в консоль
logger.add(
    sys.stdout,
    level=settings.LOG_LEVEL,
    colorize=True,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan> | "
        "<level>{message}</level>"
    ),
)

# Логування у файл
logger.add(
    LOG_DIR / "{time:YYYY-MM-DD}.log",
    level=settings.LOG_LEVEL,
    rotation="00:00",
    retention="30 days",
    encoding="utf-8",
    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level: <8} | "
        "{name}:{function} | "
        "{message}"
    ),
)

__all__ = ["logger"]
