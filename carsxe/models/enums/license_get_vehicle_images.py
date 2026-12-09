from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseGetVehicleImages(str, Enum):
    """Filter images by license type. Leave blank to return all images."""

    PUBLIC = "Public"
    SHARE = "Share"
    SHARE_COMMERCIALLY = "ShareCommercially"
    MODIFY = "Modify"
    MODIFY_COMMERCIALLY = "ModifyCommercially"

    __str__ = str.__str__


LicenseGetVehicleImagesOrStr: TypeAlias = Annotated[
    LicenseGetVehicleImages | str, open_enum_validator(LicenseGetVehicleImages)
]
