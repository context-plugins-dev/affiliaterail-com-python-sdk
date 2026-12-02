from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListModel(SdkBaseModel):
    id: str
    """Prefixed id (``fls_…``)"""

    name: str


class ListModelDict(TypedDict):
    id: str
    name: str
