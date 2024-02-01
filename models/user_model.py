from pydantic import BaseModel, EmailStr
from utils import generate_timestamp


class User(BaseModel):
    user_id: str
    email: EmailStr
    full_name: str
    location_id: str = ""
    profile_info: str = ""
    created_at: int = generate_timestamp()
