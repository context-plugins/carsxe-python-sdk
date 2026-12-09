from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatVariantJgsrfi(str, Enum):
    """The format of the response. One of ``json`` or ``xml``."""

    JSON = "json"
    XML = "xml"

    __str__ = str.__str__


FormatVariantJgsrfiOrStr: TypeAlias = Annotated[FormatVariantJgsrfi | str, open_enum_validator(FormatVariantJgsrfi)]
