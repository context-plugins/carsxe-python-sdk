from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhotoTypeGetVehicleImages(str, Enum):
    """Request images of the interior, exterior or engine. Can only be used in conjunction with year, make, model and
    trim query params."""

    INTERIOR = "interior"
    EXTERIOR = "exterior"
    ENGINE = "engine"

    __str__ = str.__str__


PhotoTypeGetVehicleImagesOrStr: TypeAlias = Annotated[
    PhotoTypeGetVehicleImages | str, open_enum_validator(PhotoTypeGetVehicleImages)
]
