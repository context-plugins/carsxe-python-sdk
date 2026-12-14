from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_v1_recalls_batch_status_response import (
    DataV1RecallsBatchStatusResponse,
    DataV1RecallsBatchStatusResponseDict,
)


class V1RecallsBatchStatusResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataV1RecallsBatchStatusResponse] = UNSET


class V1RecallsBatchStatusResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataV1RecallsBatchStatusResponseDict]
