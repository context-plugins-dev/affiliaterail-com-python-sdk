from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindActor(str, Enum):
    MEMBER = "member"
    SYSTEM = "system"

    __str__ = str.__str__


KindActorOrStr: TypeAlias = Annotated[KindActor | str, open_enum_validator(KindActor)]
