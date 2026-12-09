from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionGetMarketValueV2(str, Enum):
    """The overall condition of the vehicle."""

    EXCELLENT = "excellent"
    CLEAN = "clean"
    AVERAGE = "average"
    ROUGH = "rough"

    __str__ = str.__str__


ConditionGetMarketValueV2OrStr: TypeAlias = Annotated[
    ConditionGetMarketValueV2 | str, open_enum_validator(ConditionGetMarketValueV2)
]
