from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindAffiliaterailComRecruitAffiliatesWebhooksApi(str, Enum):
    """``slack`` sends a Slack message to a Slack incoming webhook address instead of signed JSON"""

    WEBHOOK = "webhook"
    SLACK = "slack"

    __str__ = str.__str__


KindAffiliaterailComRecruitAffiliatesWebhooksApiOrStr: TypeAlias = Annotated[
    KindAffiliaterailComRecruitAffiliatesWebhooksApi | str,
    open_enum_validator(KindAffiliaterailComRecruitAffiliatesWebhooksApi),
]
