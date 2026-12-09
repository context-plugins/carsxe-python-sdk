from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result1 import Result1, Result1Dict


class PlaterecognitionResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    message: Optional[str] = UNSET
    results: Optional[list[Result1]] = UNSET
    processing_time: Optional[float] = UNSET


class PlaterecognitionResponseDict(TypedDict):
    success: NotRequired[bool]
    message: NotRequired[str]
    results: NotRequired[list[Result1Dict]]
    processing_time: NotRequired[float]
