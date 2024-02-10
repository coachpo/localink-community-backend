from enum import IntEnum

from pydantic import BaseModel


class ResponseType(IntEnum):
    ATTENDING = 1
    NOT_ATTENDING = 0


class EventResponse(BaseModel):
    event_id: str
    user_id: str
    response_type: ResponseType
    responsed_at: str
