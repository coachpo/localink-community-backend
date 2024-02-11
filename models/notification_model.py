from pydantic import BaseModel

from utils import generate_timestamp


class Notification(BaseModel):
    id: str
    user_id: str
    type: str
    message: str
    title: str
    read: bool
    created_at: int = generate_timestamp()