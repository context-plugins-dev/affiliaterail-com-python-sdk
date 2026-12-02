from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .deal import Deal, DealDict
from .do_not_contact import DoNotContact, DoNotContactDict
from .enums.channel import ChannelOrStr
from .enums.fit import FitOrStr
from .enums.hide_reason import HideReasonOrStr
from .enums.stage import StageOrStr
from .finder_evidence import FinderEvidence, FinderEvidenceDict
from .finder_metric import FinderMetric, FinderMetricDict
from .list_model import ListModel, ListModelDict


class FinderProspectDetail(SdkBaseModel):
    id: str
    """Prefixed id (``fdi_…``)"""

    object_: Literal["finder_prospect"] = Field(default="finder_prospect", alias="object")
    brand_id: str
    """Prefixed id (``fbr_…``)"""

    channel: ChannelOrStr
    source: str
    key: str
    """The domain, or the YouTube channel id"""

    name: str
    url: str | None
    country: str | None
    language: str | None
    score: int | None
    """0 to 100. Null on YouTube rows until the YouTube score is switched on."""

    fit: FitOrStr | None
    fit_label: str | None
    metrics: list[FinderMetric]
    evidence: list[FinderEvidence]
    is_new: bool
    saved: bool
    saved_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    hidden: bool
    hidden_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    hide_reason: HideReasonOrStr | None
    stage: StageOrStr | None
    assignee_user_id: str | None
    list_ids: list[str]
    tags: list[str]
    note: str | None
    email: str | None
    """Revealed address. Always null on a row marked do not contact."""

    email_verification: str | None
    email_revealed_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    do_not_contact: DoNotContact | None
    deal: Deal | None
    follow_up_on: str | None
    """The follow-up date a teammate set, ``YYYY-MM-DD``, or null. The card shows as due from the start of that day
    (UTC)."""

    last_seen_at: RFC3339DateTime | None
    """ISO-8601, UTC"""

    created_at: RFC3339DateTime
    """ISO-8601, UTC"""

    updated_at: RFC3339DateTime
    """ISO-8601, UTC"""

    lists: list[ListModel]
    """The lists this prospect is on"""


class FinderProspectDetailDict(TypedDict):
    id: str
    object_: Literal["finder_prospect"]
    brand_id: str
    channel: ChannelOrStr
    source: str
    key: str
    name: str
    url: str | None
    country: str | None
    language: str | None
    score: int | None
    fit: FitOrStr | None
    fit_label: str | None
    metrics: list[FinderMetricDict]
    evidence: list[FinderEvidenceDict]
    is_new: bool
    saved: bool
    saved_at: RFC3339DateTime | None
    hidden: bool
    hidden_at: RFC3339DateTime | None
    hide_reason: HideReasonOrStr | None
    stage: StageOrStr | None
    assignee_user_id: str | None
    list_ids: list[str]
    tags: list[str]
    note: str | None
    email: str | None
    email_verification: str | None
    email_revealed_at: RFC3339DateTime | None
    do_not_contact: DoNotContactDict | None
    deal: DealDict | None
    follow_up_on: str | None
    last_seen_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    lists: list[ListModelDict]
