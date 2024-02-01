from pydantic import BaseModel


class EventResponse(BaseModel):
    event_id: str
    user_id: str
    response_status: str
    responsed_at: str
