"""
Naipy - Python wrapper for Naver API.

A simple and efficient library for using Naver APIs (Search, Papago Translation) in Python.
Supports both synchronous and asynchronous operations.

Examples:
    Synchronous search:
        >>> from naipy import sync
        >>> search = sync.Search(client_id="YOUR_ID", client_secret="YOUR_SECRET")
        >>> result = search.image("python")

    Asynchronous search:
        >>> import asyncio
        >>> from naipy import client
        >>>
        >>> async def main():
        ...     search = client.Search(client_id="YOUR_ID", client_secret="YOUR_SECRET")
        ...     result = await search.image("python")
        ...
        >>> asyncio.run(main())
"""

__version__ = "3.0.0"
__author__ = "devksy"
__email__ = "d3vksy@gmail.com"
__license__ = "MIT"

from naipy import client, sync

__all__ = ["client", "sync", "__version__"]
