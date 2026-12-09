from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DisableIntVinDecodingGetVehicleSpecs(str, Enum):
    """Set to ``1`` to disable the International VIN decoding fallback and return an error instead of a potential
    partial response."""

    _1 = "1"

    __str__ = str.__str__


DisableIntVinDecodingGetVehicleSpecsOrStr: TypeAlias = Annotated[
    DisableIntVinDecodingGetVehicleSpecs | str, open_enum_validator(DisableIntVinDecodingGetVehicleSpecs)
]
