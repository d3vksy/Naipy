"""HTTP request utilities for Naipy API."""

import warnings
from typing import Any, Dict, Union

import aiohttp

from naipy.config import COMMON_HEADERS, NAVER_API_BASE_URL, DEFAULT_CLIENT_ID, DEFAULT_CLIENT_SECRET
from naipy.error import raise_for_status, ValidationError


class NaipyRequest:
    """Base class for async HTTP requests to Naver API."""

    def __init__(self, client_id: str | None = None, client_secret: str | None = None) -> None:
        """
        Initialize Naipy async request handler.

        Args:
            client_id: Naver API Client ID. Uses sample key if not provided.
            client_secret: Naver API Client Secret. Uses sample key if not provided.
        """
        if not client_id or not client_secret:
            self.client_id = DEFAULT_CLIENT_ID
            self.client_secret = DEFAULT_CLIENT_SECRET
            warnings.warn(
                "Using sample key. For production use, please provide your own client_id and client_secret "
                "from https://developers.naver.com",
                UserWarning,
                stacklevel=2,
            )
        else:
            self.client_id = client_id
            self.client_secret = client_secret

    async def request(
        self, method: str, endpoint: str, params: Dict[str, Union[str, int]] | None = None
    ) -> Dict[str, Any]:
        """
        Make an async HTTP request to Naver API.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            params: Query/form parameters

        Returns:
            JSON response from API

        Raises:
            ValidationError: If parameters are invalid
            HTTPException: If API request fails
        """
        if not endpoint:
            raise ValidationError("Endpoint cannot be empty")

        headers = {
            **COMMON_HEADERS,
            "X-Naver-Client-Id": self.client_id,
            "X-Naver-Client-Secret": self.client_secret,
        }

        url = NAVER_API_BASE_URL + endpoint

        async with aiohttp.ClientSession(headers=headers) as session:
            async with session.request(method, url=url, params=params or {}) as response:
                status_code = response.status

                if status_code == 200:
                    return await response.json()

                error_text = await response.text()
                raise_for_status(status_code, error_text)

    async def get_search(self, tag: str, params: Dict[str, Union[str, int]] | None = None) -> Dict[str, Any]:
        """
        Make a GET request to search API.

        Args:
            tag: Search type (image, blog, etc.)
            params: Search parameters

        Returns:
            JSON response from search API
        """
        return await self.request("GET", f"search/{tag}", params)

    async def get_translation(self, tag: str, params: Dict[str, Union[str, int]] | None = None) -> Dict[str, Any]:
        """
        Make a POST request to Papago translation API.

        Args:
            tag: Translation API type (detectLangs, n2mt, etc.)
            params: Translation parameters

        Returns:
            JSON response from translation API
        """
        return await self.request("POST", f"papago/{tag}", params)
