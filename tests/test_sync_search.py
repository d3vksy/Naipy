"""Tests for sync search client."""

import pytest

from naipy.sync import Search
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


class TestSyncSearch:
    """Test synchronous search functionality."""

    def test_image_search(self, sync_search: Search) -> None:
        """Test image search."""
        result = sync_search.image(SEARCH_QUERY)
        assert isinstance(result, ImageNaipy)
        assert result.data is not None
        assert isinstance(result.items, list)

    def test_blog_search(self, sync_search: Search) -> None:
        """Test blog search."""
        result = sync_search.blog(SEARCH_QUERY)
        assert isinstance(result, BlogNaipy)
        assert result.data is not None
        assert result.bloggername or result.link

    def test_book_search(self, sync_search: Search) -> None:
        """Test book search."""
        result = sync_search.book(SEARCH_QUERY)
        assert isinstance(result, BookNaipy)
        assert result.data is not None

    def test_encyc_search(self, sync_search: Search) -> None:
        """Test encyclopedia search."""
        result = sync_search.encyc(SEARCH_QUERY)
        assert isinstance(result, EncycNaipy)
        assert result.data is not None

    def test_cafearticle_search(self, sync_search: Search) -> None:
        """Test cafe article search."""
        result = sync_search.cafearticle(SEARCH_QUERY)
        assert isinstance(result, CafearticleNaipy)
        assert result.data is not None

    def test_kin_search(self, sync_search: Search) -> None:
        """Test Naver Kin search."""
        result = sync_search.kin(SEARCH_QUERY)
        assert isinstance(result, KinNaipy)
        assert result.data is not None

    def test_webkr_search(self, sync_search: Search) -> None:
        """Test website search."""
        result = sync_search.webkr(SEARCH_QUERY)
        assert isinstance(result, WebkrNaipy)
        assert result.data is not None

    def test_shop_search(self, sync_search: Search) -> None:
        """Test shopping search."""
        result = sync_search.shop(SEARCH_QUERY)
        assert isinstance(result, ShopNaipy)
        assert result.data is not None

    def test_doc_search(self, sync_search: Search) -> None:
        """Test document search."""
        result = sync_search.doc(SEARCH_QUERY)
        assert isinstance(result, DocNaipy)
        assert result.data is not None

    def test_search_result_properties(self, sync_search: Search) -> None:
        """Test search result properties."""
        result = sync_search.image(SEARCH_QUERY)
        
        # Test image-specific properties
        title = result.title
        link = result.link
        thumbnail = result.thumbnail
        
        assert isinstance(title, str)
        assert isinstance(link, str)
        assert isinstance(thumbnail, str)
