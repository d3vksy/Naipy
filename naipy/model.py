from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class BaseNaipy:
    """Base class for Naipy response models."""

    data: Dict[str, Any] = field(repr=False)
    """Raw response data from API"""


@dataclass(frozen=True)
class DetectNaipy(BaseNaipy):
    """Language detection response model."""

    langCode: Optional[str] = field(repr=True, compare=True, default=None)
    """Detected language code"""


@dataclass(frozen=True)
class N2mtNaipy(BaseNaipy):
    """Translation response model."""

    srcLangType: Optional[str] = field(repr=True, compare=True, default=None)
    """Source language type"""
    tarLangType: Optional[str] = field(repr=True, compare=True, default=None)
    """Target language type"""
    translatedText: Optional[str] = field(repr=True, compare=True, default=None)
    """Translated text"""
    engineType: Optional[str] = field(repr=True, compare=True, default=None)
    """Engine type"""
    pivot: Optional[str] = field(repr=True, compare=True, default=None)
    """Pivot language"""
    dict: Optional[str] = field(repr=True, compare=True, default=None)
    """Dictionary information"""
    tarDict: Optional[str] = field(repr=True, compare=True, default=None)
    """Target dictionary information"""

    @property
    def json(self) -> Dict[str, Any]:
        """Return JSON representation of translation result."""
        return {
            "srcLangType": self.srcLangType,
            "tarLangType": self.tarLangType,
            "text": self.translatedText,
        }


@dataclass(frozen=True)
class SearchNaipy(BaseNaipy):
    """Base class for search response models."""

    lastBuildDate: Optional[str] = field(repr=True, compare=True, default=None)
    """Time when search result was generated"""
    total: Optional[int] = field(repr=True, compare=True, default=None)
    """Total number of search results"""
    start: Optional[int] = field(repr=True, compare=True, default=None)
    """Start point of search results"""
    display: Optional[int] = field(repr=True, compare=True, default=None)
    """Number of displayed results"""
    items: Optional[List[Dict[str, Any]]] = field(repr=True, compare=True, default=None)
    """List of search result items"""
    item: Optional[Dict[str, Any]] = field(repr=True, compare=True, default=None)
    """Single selected item from items"""


@dataclass(frozen=True)
class ImageNaipy(SearchNaipy):
    """Image search result model."""

    @property
    def title(self) -> str:
        """Title of the search result image"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result image"""
        return self.item.get("link", "") if self.item else ""

    @property
    def thumbnail(self) -> str:
        """Thumbnail link of the search result image"""
        return self.item.get("thumbnail", "") if self.item else ""

    @property
    def sizeheight(self) -> str:
        """Thumbnail height of the search result image"""
        return self.item.get("sizeheight", "") if self.item else ""

    @property
    def sizewidth(self) -> str:
        """Width of the search result image"""
        return self.item.get("sizewidth", "") if self.item else ""


@dataclass(frozen=True)
class BlogNaipy(SearchNaipy):
    """Blog search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""

    @property
    def bloggername(self) -> str:
        """Name of the blogger who wrote the post"""
        return self.item.get("bloggername", "") if self.item else ""

    @property
    def bloggerlink(self) -> str:
        """Hypertext link of the blogger"""
        return self.item.get("bloggerlink", "") if self.item else ""

    @property
    def postdate(self) -> str:
        """Date when the post was published"""
        return self.item.get("postdate", "") if self.item else ""


@dataclass(frozen=True)
class BookNaipy(SearchNaipy):
    """Book search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def image(self) -> str:
        """URL of the thumbnail image"""
        return self.item.get("image", "") if self.item else ""

    @property
    def author(self) -> str:
        """Author information"""
        return self.item.get("author", "") if self.item else ""

    @property
    def discount(self) -> str:
        """Discount price information"""
        return self.item.get("discount", "") if self.item else ""

    @property
    def publisher(self) -> str:
        """Publisher information"""
        return self.item.get("publisher", "") if self.item else ""

    @property
    def pubdate(self) -> str:
        """Publication date information"""
        return self.item.get("pubdate", "") if self.item else ""

    @property
    def isbn(self) -> str:
        """International Standard Book Number"""
        return self.item.get("isbn", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""


@dataclass(frozen=True)
class EncycNaipy(SearchNaipy):
    """Encyclopedia search result model."""

    @property
    def title(self) -> str:
        """Title of the search result encyclopedia entry"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result encyclopedia"""
        return self.item.get("link", "") if self.item else ""

    @property
    def thumbnail(self) -> str:
        """Thumbnail link URL of the image"""
        return self.item.get("thumbnail", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""


@dataclass(frozen=True)
class CafearticleNaipy(SearchNaipy):
    """Cafe article search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""

    @property
    def cafename(self) -> str:
        """Name of the cafe where the document was written"""
        return self.item.get("cafename", "") if self.item else ""

    @property
    def cafeurl(self) -> str:
        """Hypertext link of the cafe where the document was written"""
        return self.item.get("cafeurl", "") if self.item else ""


@dataclass(frozen=True)
class KinNaipy(SearchNaipy):
    """Naver Kin (Q&A) search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""


@dataclass(frozen=True)
class WebkrNaipy(SearchNaipy):
    """Web search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""


@dataclass(frozen=True)
class ShopNaipy(SearchNaipy):
    """Shopping search result model."""

    @property
    def title(self) -> str:
        """Title of the search result document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def image(self) -> str:
        """URL of the thumbnail image"""
        return self.item.get("image", "") if self.item else ""

    @property
    def lprice(self) -> str:
        """Lowest price"""
        return self.item.get("lprice", "") if self.item else ""

    @property
    def hprice(self) -> Optional[str]:
        """Highest price"""
        return self.item.get("hprice") if self.item and self.item.get("hprice") else None

    @property
    def mallName(self) -> str:
        """Name of the shopping mall"""
        return self.item.get("mallName", "") if self.item else ""

    @property
    def productId(self) -> Optional[int]:
        """ID of the product"""
        try:
            return int(self.item.get("productId", 0)) if self.item else None
        except (ValueError, TypeError):
            return None

    @property
    def productType(self) -> Optional[int]:
        """Product category information"""
        try:
            return int(self.item.get("productType", 0)) if self.item else None
        except (ValueError, TypeError):
            return None

    @property
    def brand(self) -> str:
        """Brand name of the product"""
        return self.item.get("brand", "") if self.item else ""

    @property
    def maker(self) -> str:
        """Manufacturer name of the product"""
        return self.item.get("maker", "") if self.item else ""

    @property
    def category(self) -> List[str]:
        """Product category information"""
        if not self.item:
            return []
        result = []
        for i in range(1, 5):
            cat_key = f"category{i}"
            if cat_key in self.item:
                result.append(self.item[cat_key])
        return result


@dataclass(frozen=True)
class DocNaipy(SearchNaipy):
    """Document search result model."""

    @property
    def title(self) -> str:
        """Title of the document"""
        return self.item.get("title", "") if self.item else ""

    @property
    def link(self) -> str:
        """Hypertext link of the search result document"""
        return self.item.get("link", "") if self.item else ""

    @property
    def description(self) -> str:
        """Description of the search result document"""
        return self.item.get("description", "") if self.item else ""
