from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindFinderCloneSeed(str, Enum):
    WEBSITE = "website"
    YOUTUBE = "youtube"
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"
    NEWSLETTER = "newsletter"
    PODCAST = "podcast"

    __str__ = str.__str__


KindFinderCloneSeedOrStr: TypeAlias = Annotated[KindFinderCloneSeed | str, open_enum_validator(KindFinderCloneSeed)]
