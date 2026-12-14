from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindFinderWebhookEndpointCreate(str, Enum):
    WEBHOOK = "webhook"
    SLACK = "slack"

    __str__ = str.__str__


KindFinderWebhookEndpointCreateOrStr: TypeAlias = Annotated[
    KindFinderWebhookEndpointCreate | str, open_enum_validator(KindFinderWebhookEndpointCreate)
]
