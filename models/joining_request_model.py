from enum import IntEnum
from utils import generate_timestamp

from pydantic import BaseModel


class RequestStatus(IntEnum):
    PENDING = 1
    ACCEPTED = 2
    REJECTED = 3


class JoiningRequest(BaseModel):
    user_id: str
    channel_id: str
    request_status: RequestStatus = RequestStatus.PENDING
    requested_at: int = generate_timestamp()