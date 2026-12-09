from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AngleGetVehicleImages(str, Enum):
    """The angle to show the car in."""

    FRONT = "front"
    SIDE = "side"
    BACK = "back"

    __str__ = str.__str__


AngleGetVehicleImagesOrStr: TypeAlias = Annotated[
    AngleGetVehicleImages | str, open_enum_validator(AngleGetVehicleImages)
]
