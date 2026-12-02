from __future__ import annotations

from typing import TypeAlias

from ..condition import Condition, ConditionDict
from ..condition1 import Condition1, Condition1Dict
from ..condition2 import Condition2, Condition2Dict
from ..condition3 import Condition3, Condition3Dict

Condition4: TypeAlias = Condition | Condition1 | Condition2 | Condition3
"""A comparison ``{ field, op, value }`` or a group ``{ all: [...] }``, ``{ any: [...] }``, ``{ not: ... }``. Numeric
ranges are inclusive."""

Condition4Dict: TypeAlias = ConditionDict | Condition1Dict | Condition2Dict | Condition3Dict
