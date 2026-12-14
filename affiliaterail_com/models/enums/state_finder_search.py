from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateFinderSearch(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    STOPPED_AT_CEILING = "stopped_at_ceiling"

    __str__ = str.__str__


StateFinderSearchOrStr: TypeAlias = Annotated[StateFinderSearch | str, open_enum_validator(StateFinderSearch)]
