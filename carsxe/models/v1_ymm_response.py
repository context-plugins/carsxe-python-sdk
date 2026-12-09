from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1YmmResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    best_match: Optional[dict[str, Any]] = Field(default=UNSET, alias="bestMatch")
    trim_options: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="trimOptions")
    input: Optional[dict[str, Any]] = UNSET
    timestamp: Optional[str] = UNSET


class V1YmmResponseDict(TypedDict):
    success: NotRequired[bool]
    best_match: NotRequired[dict[str, Any]]
    trim_options: NotRequired[list[dict[str, Any]]]
    input: NotRequired[dict[str, Any]]
    timestamp: NotRequired[str]
