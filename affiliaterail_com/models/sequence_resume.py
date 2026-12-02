from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SequenceResume(SdkBaseModel):
    program_id: str


class SequenceResumeDict(TypedDict):
    program_id: str
