from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_v1_recalls_batch_results_response import (
    DataV1RecallsBatchResultsResponse,
    DataV1RecallsBatchResultsResponseDict,
)


class V1RecallsBatchResultsResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataV1RecallsBatchResultsResponse] = UNSET


class V1RecallsBatchResultsResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataV1RecallsBatchResultsResponseDict]
