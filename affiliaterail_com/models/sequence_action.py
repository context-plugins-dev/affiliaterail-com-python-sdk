from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SequenceAction(SdkBaseModel):
    program_id: str


class SequenceActionDict(TypedDict):
    program_id: str
