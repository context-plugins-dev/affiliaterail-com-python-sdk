from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Filter(str, Enum):
    """One kind of reply"""

    INTERESTED = "interested"
    QUESTIONS = "questions"
    NOT_NOW = "not_now"
    COMPLAINTS = "complaints"
    WRONG_PERSON = "wrong_person"
    NOT_INTERESTED = "not_interested"

    __str__ = str.__str__


FilterOrStr: TypeAlias = Annotated[Filter | str, open_enum_validator(Filter)]
