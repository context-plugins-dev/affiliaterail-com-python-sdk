from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .created import Created, CreatedDict
from .payout_batch import PayoutBatch, PayoutBatchDict
from .skipped import Skipped, SkippedDict


class PayoutBatchRun(SdkBaseModel):
    object_: Literal["payout_batch_run"] = Field(default="payout_batch_run", alias="object")
    batches: list[PayoutBatch]
    created: list[Created]
    upgraded: list[str]
    refreshed: list[str]
    skipped: list[Skipped]


class PayoutBatchRunDict(TypedDict):
    object_: Literal["payout_batch_run"]
    batches: list[PayoutBatchDict]
    created: list[CreatedDict]
    upgraded: list[str]
    refreshed: list[str]
    skipped: list[SkippedDict]
