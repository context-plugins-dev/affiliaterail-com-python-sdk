from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Include: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Nothing to include on this resource"""

IncludeDict: TypeAlias = str | list[str]
