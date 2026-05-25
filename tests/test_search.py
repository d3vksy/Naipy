"""Tests for async search client."""

import pytest

from naipy.client import Search
from naipy.error import ValidationError
from naipy.model import (
    BlogNaipy,
    BookNaipy,
    CafearticleNaipy,
    DocNaipy,
    EncycNaipy,
    ImageNaipy,
    KinNaipy,
    ShopNaipy,
    WebkrNaipy,
)

SEARCH_QUERY = "네이버"


class TestAsyncSearch:
    """Test async search functionality."""

    @pytest.mark.asyncio
    async def test_image_search(self, search: Search) -> None:
        """Test image search."""
        result = await search.image(SEARCH_QUERY)
        assert isinstance(result, ImageNaipy)
        assert result.data is not None
        assert isinstance(result.items, list)

    @pytest.mark.asyncio
    async def test_blog_search(self, search: Search) -> None:
        """Test blog search."""
        result = await search.blog(SEARCH_QUERY)
        assert isinstance(result, BlogNaipy)
        assert result.data is not None
        assert result.bloggername or result.link

    @pytest.mark.asyncio
    async def test_book_search(self, search: Search) -> None:
        """Test book search."""
        result = await search.book(SEARCH_QUERY)
        assert isinstance(result, BookNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_encyc_search(self, search: Search) -> None:
        """Test encyclopedia search."""
        result = await search.encyc(SEARCH_QUERY)
        assert isinstance(result, EncycNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_cafearticle_search(self, search: Search) -> None:
        """Test cafe article search."""
        result = await search.cafearticle(SEARCH_QUERY)
        assert isinstance(result, CafearticleNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_kin_search(self, search: Search) -> None:
        """Test Naver Kin search."""
        result = await search.kin(SEARCH_QUERY)
        assert isinstance(result, KinNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_webkr_search(self, search: Search) -> None:
        """Test website search."""
        result = await search.webkr(SEARCH_QUERY)
        assert isinstance(result, WebkrNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_shop_search(self, search: Search) -> None:
        """Test shopping search."""
        result = await search.shop(SEARCH_QUERY)
        assert isinstance(result, ShopNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_doc_search(self, search: Search) -> None:
        """Test document search."""
        result = await search.doc(SEARCH_QUERY)
        assert isinstance(result, DocNaipy)
        assert result.data is not None

    @pytest.mark.asyncio
    async def test_search_result_properties(self, search: Search) -> None:
        """Test search result properties."""
        result = await search.image(SEARCH_QUERY)
        
        # Test image-specific properties
        title = result.title
        link = result.link
        thumbnail = result.thumbnail
        
        assert isinstance(title, str)
        assert isinstance(link, str)
        assert isinstance(thumbnail, str)
