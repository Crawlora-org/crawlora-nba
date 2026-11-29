"""Typed NBA client for the Crawlora hosted API."""

from .platform import NBAClient, AsyncNBAClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NBAClient
AsyncClient = AsyncNBAClient
__version__ = '0.2.0'
DISPLAY_NAME = 'NBA'
PLATFORM = 'nba'
CONTRACT_REVISION = 'sha256:8a0e7e8a299ab7a8eb462aeb2dfab24d2452580e0f0d964ee5851aa31976f904'

__all__ = [
    "NBAClient", "AsyncNBAClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
