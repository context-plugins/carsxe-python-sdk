from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result import Result, ResultDict


class DataV1RecallsBatchResultsResponse(SdkBaseModel):
    job: Optional[dict[str, Any]] = UNSET
    results: Optional[list[Result]] = UNSET


class DataV1RecallsBatchResultsResponseDict(TypedDict):
    job: NotRequired[dict[str, Any]]
    results: NotRequired[list[ResultDict]]
