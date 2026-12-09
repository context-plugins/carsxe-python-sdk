from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeepdataGetYearMakeModel(str, Enum):
    """Return all trim options available for the year, make and model. Set to ``1`` to use."""

    _1 = "1"

    __str__ = str.__str__


DeepdataGetYearMakeModelOrStr: TypeAlias = Annotated[
    DeepdataGetYearMakeModel | str, open_enum_validator(DeepdataGetYearMakeModel)
]
