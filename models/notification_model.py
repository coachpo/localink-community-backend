from pydantic import BaseModel

from utils import generate_timestamp


class Notification(BaseModel):
    user_id: str
    type: str
    message: str
    created_at: int = generate_timestamp()
