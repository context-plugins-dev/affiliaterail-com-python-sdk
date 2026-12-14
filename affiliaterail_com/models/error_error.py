from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_with_type import ErrorWithType, ErrorWithTypeDict


class ErrorError(SdkBaseModel):
    error: ErrorWithType


class ErrorErrorDict(TypedDict):
    error: ErrorWithTypeDict
