"""Synchronous client for Naipy API."""

import random
import warnings
from typing import Any, Dict, List, Union

import requests

from naipy.config import COMMON_HEADERS, NAVER_API_BASE_URL, DEFAULT_CLIENT_ID, DEFAULT_CLIENT_SECRET
from naipy.error import raise_for_status, ValidationError
from naipy.model import (
    BlogNaipy,
    BookNaipy,
    CafearticleNaipy,
    DetectNaipy,
    DocNaipy,
    EncycNaipy,
    ImageNaipy,
    KinNaipy,
    N2mtNaipy,
    ShopNaipy,
    WebkrNaipy,
)


class SyncNaipyRequest:
    """Base class for synchronous HTTP requests to Naver API."""

    def __init__(self, client_id: str | None = None, client_secret: str | None = None) -> None:
        """
        Initialize Naipy sync request handler.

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

    def request(
        self, method: str, endpoint: str, params: Dict[str, Union[str, int]] | None = None
    ) -> Dict[str, Any]:
        """
        Make a synchronous HTTP request to Naver API.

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

        response = requests.request(method, url=url, headers=headers, params=params or {})
        status_code = response.status_code

        if status_code == 200:
            return response.json()

        error_text = response.text
        raise_for_status(status_code, error_text)

    def get_search(self, tag: str, params: Dict[str, Union[str, int]] | None = None) -> Dict[str, Any]:
        """
        Make a GET request to search API.

        Args:
            tag: Search type (image, blog, etc.)
            params: Search parameters

        Returns:
            JSON response from search API
        """
        return self.request("GET", f"search/{tag}", params)

    def get_translation(self, tag: str, params: Dict[str, Union[str, int]] | None = None) -> Dict[str, Any]:
        """
        Make a POST request to Papago translation API.

        Args:
            tag: Translation API type (detectLangs, n2mt, etc.)
            params: Translation parameters

        Returns:
            JSON response from translation API
        """
        return self.request("POST", f"papago/{tag}", params)


class Search(SyncNaipyRequest):
    """Synchronous client for Naver Search API.

    Examples:
        >>> from naipy import sync
        >>>
        >>> search = sync.Search()
        >>> result = search.image("python")
        >>> print(result.link)
    """

    def image(self, text: str) -> ImageNaipy:
        """Search for images.

        Args:
            text: Search query string

        Returns:
            ImageNaipy: Image search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("image", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return ImageNaipy(data=data, **data)

    def blog(self, text: str) -> BlogNaipy:
        """Search for blog posts.

        Args:
            text: Search query string

        Returns:
            BlogNaipy: Blog search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("blog", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return BlogNaipy(data=data, **data)

    def book(self, text: str) -> BookNaipy:
        """Search for books.

        Args:
            text: Search query string

        Returns:
            BookNaipy: Book search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("book", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return BookNaipy(data=data, **data)

    def encyc(self, text: str) -> EncycNaipy:
        """Search for encyclopedia entries.

        Args:
            text: Search query string

        Returns:
            EncycNaipy: Encyclopedia search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("encyc", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return EncycNaipy(data=data, **data)

    def cafearticle(self, text: str) -> CafearticleNaipy:
        """Search for cafe articles.

        Args:
            text: Search query string

        Returns:
            CafearticleNaipy: Cafe article search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("cafearticle", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return CafearticleNaipy(data=data, **data)

    def kin(self, text: str) -> KinNaipy:
        """Search Naver Kin (Q&A service).

        Args:
            text: Search query string

        Returns:
            KinNaipy: Naver Kin search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("kin", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return KinNaipy(data=data, **data)

    def webkr(self, text: str) -> WebkrNaipy:
        """Search websites.

        Args:
            text: Search query string

        Returns:
            WebkrNaipy: Website search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("webkr", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return WebkrNaipy(data=data, **data)

    def shop(self, text: str) -> ShopNaipy:
        """Search shopping products.

        Args:
            text: Search query string

        Returns:
            ShopNaipy: Shopping search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("shop", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return ShopNaipy(data=data, **data)

    def doc(self, text: str) -> DocNaipy:
        """Search for documents.

        Args:
            text: Search query string

        Returns:
            DocNaipy: Document search result with random item selected
        """
        params = {"query": text}
        data = self.get_search("doc", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return DocNaipy(data=data, **data)


class Translation(SyncNaipyRequest):
    """Synchronous client for Naver Papago Translation API.

    .. deprecated:: 3.0.0
        Papago Translation API support ended on 2024-02-29.
        This class is no longer functional and will be removed in a future version.
        See: https://developers.naver.com/notice/article/14501

    Examples:
        >>> from naipy import sync
        >>>
        >>> translator = sync.Translation()
        >>> result = translator.translation("안녕하세요", "en")
        >>> print(result.translatedText)
    """

    def __init__(self, client_id: str | None = None, client_secret: str | None = None) -> None:
        """Initialize Translation client with deprecation warning."""
        warnings.warn(
            "Papago Translation API (detectLangs, n2mt) support ended on 2024-02-29. "
            "This client is deprecated and will be removed in a future version. "
            "See: https://developers.naver.com/notice/article/14501",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(client_id=client_id, client_secret=client_secret)

    def detect(self, text: str) -> DetectNaipy:
        """Detect language of text.

        .. deprecated:: 3.0.0
            This method is no longer functional. Papago API support ended 2024-02-29.

        Args:
            text: Text to detect language for

        Returns:
            DetectNaipy: Detected language information
        """
        warnings.warn(
            "detect() is deprecated. Papago API support ended 2024-02-29.",
            DeprecationWarning,
            stacklevel=2,
        )
        params = {"query": text}
        data = self.get_translation("detectLangs", params=params)
        return DetectNaipy(data=data, **data)

    def translation(self, text: str, target: str) -> N2mtNaipy:
        """Translate text to target language.

        .. deprecated:: 3.0.0
            This method is no longer functional. Papago API support ended 2024-02-29.

        Args:
            text: Text to translate
            target: Target language code (see Papago docs)

        Returns:
            N2mtNaipy: Translation result

        Raises:
            ValidationError: If text or target is invalid
        """
        warnings.warn(
            "translation() is deprecated. Papago API support ended 2024-02-29.",
            DeprecationWarning,
            stacklevel=2,
        )
        source_lang = self.detect(text).langCode
        params = {"text": text, "source": source_lang, "target": target}
        data = self.get_translation("n2mt", params=params)
        data = data["message"]["result"]
        return N2mtNaipy(data, **data)

    def dual_translation(self, text: str, targets: List[str]) -> List[N2mtNaipy]:
        """Translate text to multiple target languages.

        .. deprecated:: 3.0.0
            This method is no longer functional. Papago API support ended 2024-02-29.

        Args:
            text: Text to translate
            targets: List of target language codes

        Returns:
            List[N2mtNaipy]: Translation results for each target language
        """
        warnings.warn(
            "dual_translation() is deprecated. Papago API support ended 2024-02-29.",
            DeprecationWarning,
            stacklevel=2,
        )
        source_lang = self.detect(text).langCode

        results = []
        for target in targets:
            params = {"text": text, "source": source_lang, "target": target}
            data = self.get_translation("n2mt", params=params)
            data = data["message"]["result"]
            results.append(N2mtNaipy(data, **data))

        return results
