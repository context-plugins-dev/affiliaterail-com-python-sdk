from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .customer import Customer, CustomerDict


class CustomerList(SdkBaseModel):
    data: list[Customer]
    has_more: bool
    """Pass the last object's id as ``starting_after`` to fetch the next page"""

    total_count: int
    """Count of every object matching the filters, ignoring the cursor"""


class CustomerListDict(TypedDict):
    data: list[CustomerDict]
    has_more: bool
    total_count: int
