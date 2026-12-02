from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tax_form_status import TaxFormStatus, TaxFormStatusDict


class TaxFormStatusList(SdkBaseModel):
    data: list[TaxFormStatus]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class TaxFormStatusListDict(TypedDict):
    data: list[TaxFormStatusDict]
    has_more: bool
    total_count: int
