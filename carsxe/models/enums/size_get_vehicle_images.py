from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SizeGetVehicleImages(str, Enum):
    """Request images of a given size. Defaults to all sizes."""

    SMALL = "Small"
    MEDIUM = "Medium"
    LARGE = "Large"
    WALLPAPER = "Wallpaper"
    ALL = "All"

    __str__ = str.__str__


SizeGetVehicleImagesOrStr: TypeAlias = Annotated[SizeGetVehicleImages | str, open_enum_validator(SizeGetVehicleImages)]
