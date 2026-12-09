from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DecodeVinDecodeUsPlate(str, Enum):
    """Set to ``true`` or ``1`` to decode the resolved VIN and include a ``vehicle_specs`` object in the response
    (identical in shape to the Specifications endpoint response)."""

    TRUE = "true"
    _1 = "1"

    __str__ = str.__str__


DecodeVinDecodeUsPlateOrStr: TypeAlias = Annotated[
    DecodeVinDecodeUsPlate | str, open_enum_validator(DecodeVinDecodeUsPlate)
]
