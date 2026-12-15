"""Typed PineDrama client for the Crawlora hosted API."""

from .platform import PineDramaClient, AsyncPineDramaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PineDramaClient
AsyncClient = AsyncPineDramaClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PineDrama'
PLATFORM = 'pinedrama'
CONTRACT_REVISION = 'sha256:e525f014cf71bdc48c54fb7bf8d2d6255dea839c0139cab5177d3f671bf08840'

__all__ = [
    "PineDramaClient", "AsyncPineDramaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
