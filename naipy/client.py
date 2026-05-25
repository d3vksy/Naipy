"""Async client for Naipy API."""

import random
import warnings
from typing import List

from naipy.http import NaipyRequest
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


class Search(NaipyRequest):
    """Async client for Naver Search API.

    Examples:
        >>> import asyncio
        >>> from naipy import client
        >>>
        >>> async def main():
        ...     search = client.Search()
        ...     result = await search.image("python")
        ...     print(result.link)
        >>>
        >>> asyncio.run(main())
    """

    async def image(self, text: str) -> ImageNaipy:
        """Search for images.

        Args:
            text: Search query string

        Returns:
            ImageNaipy: Image search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("image", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return ImageNaipy(data=data, **data)

    async def blog(self, text: str) -> BlogNaipy:
        """Search for blog posts.

        Args:
            text: Search query string

        Returns:
            BlogNaipy: Blog search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("blog", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return BlogNaipy(data=data, **data)

    async def book(self, text: str) -> BookNaipy:
        """Search for books.

        Args:
            text: Search query string

        Returns:
            BookNaipy: Book search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("book", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return BookNaipy(data=data, **data)

    async def encyc(self, text: str) -> EncycNaipy:
        """Search for encyclopedia entries.

        Args:
            text: Search query string

        Returns:
            EncycNaipy: Encyclopedia search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("encyc", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return EncycNaipy(data=data, **data)

    async def cafearticle(self, text: str) -> CafearticleNaipy:
        """Search for cafe articles.

        Args:
            text: Search query string

        Returns:
            CafearticleNaipy: Cafe article search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("cafearticle", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return CafearticleNaipy(data=data, **data)

    async def kin(self, text: str) -> KinNaipy:
        """Search Naver Kin (Q&A service).

        Args:
            text: Search query string

        Returns:
            KinNaipy: Naver Kin search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("kin", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return KinNaipy(data=data, **data)

    async def webkr(self, text: str) -> WebkrNaipy:
        """Search websites.

        Args:
            text: Search query string

        Returns:
            WebkrNaipy: Website search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("webkr", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return WebkrNaipy(data=data, **data)

    async def shop(self, text: str) -> ShopNaipy:
        """Search shopping products.

        Args:
            text: Search query string

        Returns:
            ShopNaipy: Shopping search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("shop", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return ShopNaipy(data=data, **data)

    async def doc(self, text: str) -> DocNaipy:
        """Search for documents.

        Args:
            text: Search query string

        Returns:
            DocNaipy: Document search result with random item selected
        """
        params = {"query": text}
        data = await self.get_search("doc", params=params)
        data["item"] = random.choice(data["items"]) if data.get("items") else None
        return DocNaipy(data=data, **data)


class Translation(NaipyRequest):
    """Async client for Naver Papago Translation API.

    .. deprecated:: 3.0.0
        Papago Translation API support ended on 2024-02-29.
        This class is no longer functional and will be removed in a future version.
        See: https://developers.naver.com/notice/article/14501

    Examples:
        >>> import asyncio
        >>> from naipy import client
        >>>
        >>> async def main():
        ...     translator = client.Translation()
        ...     result = await translator.translation("안녕하세요", "en")
        ...     print(result.translatedText)
        >>>
        >>> asyncio.run(main())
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

    async def detect(self, text: str) -> DetectNaipy:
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
        data = await self.get_translation("detectLangs", params=params)
        return DetectNaipy(data=data, **data)

    async def translation(self, text: str, target: str) -> N2mtNaipy:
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
        source_detect = await self.detect(text)
        source = source_detect.langCode
        params = {"text": text, "source": source, "target": target}
        data = await self.get_translation("n2mt", params=params)
        data = data["message"]["result"]
        return N2mtNaipy(data, **data)

    async def dual_translation(self, text: str, targets: List[str]) -> List[N2mtNaipy]:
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
        source_detect = await self.detect(text)
        source = source_detect.langCode

        results = []
        for target in targets:
            params = {"text": text, "source": source, "target": target}
            data = await self.get_translation("n2mt", params=params)
            data = data["message"]["result"]
            results.append(N2mtNaipy(data, **data))

        return results
