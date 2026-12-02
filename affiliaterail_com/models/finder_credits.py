from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .finder_credit_balance import FinderCreditBalance, FinderCreditBalanceDict


class FinderCredits(SdkBaseModel):
    object_: Literal["finder_credits"] = Field(default="finder_credits", alias="object")
    balances: list[FinderCreditBalance]


class FinderCreditsDict(TypedDict):
    object_: Literal["finder_credits"]
    balances: list[FinderCreditBalanceDict]
