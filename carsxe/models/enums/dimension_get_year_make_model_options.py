from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionGetYearMakeModelOptions(str, Enum):
    """Return exactly this array when required filters are present. If omitted, the response is inferred automatically
    from ``make``/``model``/``year``."""

    YEARS = "years"
    MAKES = "makes"
    MODELS = "models"
    TRIMS = "trims"
    VARIANTS = "variants"

    __str__ = str.__str__


DimensionGetYearMakeModelOptionsOrStr: TypeAlias = Annotated[
    DimensionGetYearMakeModelOptions | str, open_enum_validator(DimensionGetYearMakeModelOptions)
]
