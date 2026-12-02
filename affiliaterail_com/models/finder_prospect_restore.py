from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FinderProspectRestore(SdkBaseModel):
    ids: list[str]
    """1 to 100 prospect ids"""


class FinderProspectRestoreDict(TypedDict):
    ids: list[str]
