from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1InternationalVinDecoderResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    input: Optional[dict[str, Any]] = UNSET
    attributes: Optional[dict[str, Any]] = UNSET
    """Decoded vehicle attributes."""

    timestamp: Optional[str] = UNSET


class V1InternationalVinDecoderResponseDict(TypedDict):
    success: NotRequired[bool]
    input: NotRequired[dict[str, Any]]
    attributes: NotRequired[dict[str, Any]]
    timestamp: NotRequired[str]
