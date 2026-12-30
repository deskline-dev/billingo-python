"""Deskline Billingo SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineBillingoClient, BoundBillingoConsumer, __version__
from .async_client import AsyncBoundBillingoConsumer, AsyncDesklineBillingoClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundBillingoConsumer",
    "AsyncDesklineBillingoClient",
    "BoundBillingoConsumer",
    "DesklineBillingoClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
