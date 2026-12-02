from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .brand import Brand, BrandDict
from .enums.platform import PlatformOrStr
from .enums.size_band import SizeBandOrStr


class FinderCloneProfileBody(SdkBaseModel):
    topics: list[str]
    """Two to six things they make content about, in the words a viewer would search. Each one becomes a website and a
    YouTube search."""

    audience: str
    """Who watches or reads them, in one line"""

    formats: list[str]
    """Reviews, tutorials, comparisons and so on"""

    platforms: list[PlatformOrStr]
    brands: list[Brand]
    """Brands they already promote. The search also looks for others who promote them."""

    size_band: SizeBandOrStr
    """nano is under 10k followers, micro 10k to 100k, mid 100k to 1m, macro over 1m"""

    language: str
    """Two-letter language code"""

    hashtags: list[str]
    """Without the #. Each one becomes an Instagram and TikTok search."""


class FinderCloneProfileBodyDict(TypedDict):
    topics: list[str]
    audience: str
    formats: list[str]
    platforms: list[PlatformOrStr]
    brands: list[BrandDict]
    size_band: SizeBandOrStr
    language: str
    hashtags: list[str]
