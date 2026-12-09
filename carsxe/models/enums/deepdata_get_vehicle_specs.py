from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeepdataGetVehicleSpecs(str, Enum):
    """Request extra data. Set to ``1`` to use. Significantly slower than the regular request but retrieves additional
    data."""

    _1 = "1"

    __str__ = str.__str__


DeepdataGetVehicleSpecsOrStr: TypeAlias = Annotated[
    DeepdataGetVehicleSpecs | str, open_enum_validator(DeepdataGetVehicleSpecs)
]
