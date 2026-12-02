from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Processor(str, Enum):
    STRIPE = "stripe"
    PADDLE = "paddle"
    CHARGEBEE = "chargebee"
    MANUAL = "manual"
    API = "api"

    __str__ = str.__str__


ProcessorOrStr: TypeAlias = Annotated[Processor | str, open_enum_validator(Processor)]
