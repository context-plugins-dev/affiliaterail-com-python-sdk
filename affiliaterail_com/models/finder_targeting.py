from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.size_preference import SizePreferenceOrStr
from .enums.strictness import StrictnessOrStr


class FinderTargeting(SdkBaseModel):
    size_preference: SizePreferenceOrStr
    target_countries: list[str]
    """ISO 3166-1 alpha-2, upper case"""

    strictness: StrictnessOrStr
    """``boost`` ranks target countries higher; ``hide`` leaves known other countries out of Discover"""

    languages: list[str]
    """ISO 639-1"""


class FinderTargetingDict(TypedDict):
    size_preference: SizePreferenceOrStr
    target_countries: list[str]
    strictness: StrictnessOrStr
    languages: list[str]
