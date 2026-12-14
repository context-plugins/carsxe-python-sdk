from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_v1_recalls_batch_submit_response import (
    DataV1RecallsBatchSubmitResponse,
    DataV1RecallsBatchSubmitResponseDict,
)


class V1RecallsBatchSubmitResponse(SdkBaseModel):
    success: Optional[bool] = UNSET
    data: Optional[DataV1RecallsBatchSubmitResponse] = UNSET
    message: Optional[str] = UNSET


class V1RecallsBatchSubmitResponseDict(TypedDict):
    success: NotRequired[bool]
    data: NotRequired[DataV1RecallsBatchSubmitResponseDict]
    message: NotRequired[str]
