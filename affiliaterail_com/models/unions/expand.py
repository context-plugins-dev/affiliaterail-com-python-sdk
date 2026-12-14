from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Expand: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Relations to embed: partner, group"""

ExpandDict: TypeAlias = str | list[str]
