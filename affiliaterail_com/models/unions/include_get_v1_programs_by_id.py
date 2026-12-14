from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

IncludeGetV1ProgramsById: TypeAlias = Annotated[str | list[str] | Unknown, Field(union_mode="left_to_right")]
"""Extras to include: stats"""

IncludeGetV1ProgramsByIdDict: TypeAlias = str | list[str]
