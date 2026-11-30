"""Typed NBA client for the Crawlora hosted API."""

from .platform import NBAClient, AsyncNBAClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NBAClient
AsyncClient = AsyncNBAClient
__version__ = '0.3.0'
DISPLAY_NAME = 'NBA'
PLATFORM = 'nba'
CONTRACT_REVISION = 'sha256:a6a09e5b93851b56f379d24be340485ef2fa52d155fd336ae424f6ca2b8eb07a'

__all__ = [
    "NBAClient", "AsyncNBAClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
