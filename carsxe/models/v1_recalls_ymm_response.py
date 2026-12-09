from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data import Data, DataDict
from .input1 import Input1, Input1Dict


class V1RecallsYmmResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    input: Optional[Input1] = UNSET
    data: Optional[Data] = UNSET
    timestamp: Optional[str] = UNSET


class V1RecallsYmmResponseDict(TypedDict):
    success: NotRequired[bool]
    input: NotRequired[Input1Dict]
    data: NotRequired[DataDict]
    timestamp: NotRequired[str]
