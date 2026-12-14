from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResultCarsXeRecognitionApi(SdkBaseModel):
    plate: Optional[str] = UNSET
    box: Optional[dict[str, Any]] = UNSET
    region: Optional[dict[str, Any]] = UNSET


class ResultCarsXeRecognitionApiDict(TypedDict):
    plate: NotRequired[str]
    box: NotRequired[dict[str, Any]]
    region: NotRequired[dict[str, Any]]
