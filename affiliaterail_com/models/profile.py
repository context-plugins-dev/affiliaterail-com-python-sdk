from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .brand import Brand, BrandDict
from .enums.platform import PlatformOrStr
from .enums.size_band import SizeBandOrStr


class Profile(SdkBaseModel):
    """The profile to search on, edited or as ``clone-profile`` wrote it. Leave it out and the creators are read again
    first, which costs nothing."""

    topics: Optional[list[str]] = UNSET
    """Two to six things they make content about, in the words a viewer would search. Each one becomes a website and a
    YouTube search."""

    audience: Optional[str] = UNSET
    """Who watches or reads them, in one line"""

    formats: Optional[list[str]] = UNSET
    """Reviews, tutorials, comparisons and so on"""

    platforms: Optional[list[PlatformOrStr]] = UNSET
    brands: Optional[list[Brand]] = UNSET
    """Brands they already promote. The search also looks for others who promote them."""

    size_band: Optional[SizeBandOrStr] = UNSET
    """nano is under 10k followers, micro 10k to 100k, mid 100k to 1m, macro over 1m"""

    language: Optional[str] = UNSET
    """Two-letter language code"""

    hashtags: Optional[list[str]] = UNSET
    """Without the #. Each one becomes an Instagram and TikTok search."""


class ProfileDict(TypedDict):
    topics: NotRequired[list[str]]
    audience: NotRequired[str]
    formats: NotRequired[list[str]]
    platforms: NotRequired[list[PlatformOrStr]]
    brands: NotRequired[list[BrandDict]]
    size_band: NotRequired[SizeBandOrStr]
    language: NotRequired[str]
    hashtags: NotRequired[list[str]]
