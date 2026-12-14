from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind_finder_clone_seed import KindFinderCloneSeedOrStr


class FinderCloneSeed(SdkBaseModel):
    kind: KindFinderCloneSeedOrStr
    key: str
    """The stable key: a host, a lower-case handle, a YouTube channel ref or a podcast id"""

    url: str
    """A link a person can open"""

    label: str
    """What the app calls them"""

    prospect_id: str | None
    """Set when the creator came from ``prospect_ids``, not a pasted link"""


class FinderCloneSeedDict(TypedDict):
    kind: KindFinderCloneSeedOrStr
    key: str
    url: str
    label: str
    prospect_id: str | None
