from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .program import Program, ProgramDict


class ProgramList(SdkBaseModel):
    data: list[Program]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class ProgramListDict(TypedDict):
    data: list[ProgramDict]
    has_more: bool
    total_count: int
