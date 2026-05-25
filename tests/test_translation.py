"""Tests for async translation client."""

from typing import List

import pytest

from naipy.client import Translation
from naipy.model import DetectNaipy, N2mtNaipy

TEST_TEXT = "안녕하세요"


@pytest.mark.skip(reason="Papago API discontinued 2024-02-29")
class TestAsyncTranslation:
    """Test async translation functionality."""

    @pytest.mark.asyncio
    async def test_detect_language(self, trans: Translation) -> None:
        """Test language detection."""
        result = await trans.detect(TEST_TEXT)
        assert isinstance(result, DetectNaipy)
        assert result.data is not None
        assert result.langCode is not None

    @pytest.mark.asyncio
    async def test_translation_to_english(self, trans: Translation) -> None:
        """Test translation to English."""
        result = await trans.translation(TEST_TEXT, target="en")
        assert isinstance(result, N2mtNaipy)
        assert result.data is not None
        assert result.translatedText is not None
        assert len(result.translatedText) > 0

    @pytest.mark.asyncio
    async def test_dual_translation(self, trans: Translation) -> None:
        """Test dual translation to multiple languages."""
        targets = ["en", "ja"]
        results = await trans.dual_translation(TEST_TEXT, targets=targets)
        
        assert isinstance(results, list)
        assert len(results) == len(targets)
        
        for result in results:
            assert isinstance(result, N2mtNaipy)
            assert result.data is not None
            assert result.translatedText is not None

    @pytest.mark.asyncio
    async def test_translation_language_info(self, trans: Translation) -> None:
        """Test translation language information."""
        result = await trans.translation(TEST_TEXT, target="en")
        
        # Test translation result properties
        assert result.srcLangType is not None
        assert result.tarLangType is not None
        
        # Test json property
        json_result = result.json
        assert isinstance(json_result, dict)
        assert "text" in json_result
