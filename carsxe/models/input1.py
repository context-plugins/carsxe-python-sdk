from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Input1(SdkBaseModel):
    year: Optional[str] = UNSET
    make: Optional[str] = UNSET
    model: Optional[str] = UNSET


class Input1Dict(TypedDict):
    year: NotRequired[str]
    make: NotRequired[str]
    model: NotRequired[str]
