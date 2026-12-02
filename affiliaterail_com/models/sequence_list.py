from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sequence_model import SequenceModel, SequenceModelDict


class SequenceList(SdkBaseModel):
    data: list[SequenceModel]
    has_more: bool
    total_count: int


class SequenceListDict(TypedDict):
    data: list[SequenceModelDict]
    has_more: bool
    total_count: int
