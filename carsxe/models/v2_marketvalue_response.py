from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2MarketvalueResponse(SdkBaseModel):
    uid: Optional[str] = UNSET
    input: Optional[dict[str, Any]] = UNSET
    publish_date: Optional[str] = UNSET
    state: Optional[str] = UNSET
    country: Optional[str] = UNSET
    model_year: Optional[str] = UNSET
    make: Optional[str] = UNSET
    model: Optional[str] = UNSET
    series: Optional[str] = UNSET
    style: Optional[str] = UNSET
    class_name: Optional[str] = UNSET
    whole_xclean: Optional[dict[str, Any]] = UNSET
    whole_clean: Optional[dict[str, Any]] = UNSET
    whole_avg: Optional[dict[str, Any]] = UNSET
    whole_rough: Optional[dict[str, Any]] = UNSET
    retail_xclean: Optional[dict[str, Any]] = UNSET
    retail_clean: Optional[dict[str, Any]] = UNSET
    retail_avg: Optional[dict[str, Any]] = UNSET
    retail_rough: Optional[dict[str, Any]] = UNSET


class V2MarketvalueResponseDict(TypedDict):
    uid: NotRequired[str]
    input: NotRequired[dict[str, Any]]
    publish_date: NotRequired[str]
    state: NotRequired[str]
    country: NotRequired[str]
    model_year: NotRequired[str]
    make: NotRequired[str]
    model: NotRequired[str]
    series: NotRequired[str]
    style: NotRequired[str]
    class_name: NotRequired[str]
    whole_xclean: NotRequired[dict[str, Any]]
    whole_clean: NotRequired[dict[str, Any]]
    whole_avg: NotRequired[dict[str, Any]]
    whole_rough: NotRequired[dict[str, Any]]
    retail_xclean: NotRequired[dict[str, Any]]
    retail_clean: NotRequired[dict[str, Any]]
    retail_avg: NotRequired[dict[str, Any]]
    retail_rough: NotRequired[dict[str, Any]]
