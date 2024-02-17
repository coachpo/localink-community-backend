from enum import IntEnum
from typing import List

from pydantic import BaseModel, EmailStr

from utils import generate_timestamp


class UserType(IntEnum):
    INDIVIDUAL = 1
    BUSINESS = 2

class User(BaseModel):
    email: EmailStr
    user_type: UserType = UserType.INDIVIDUAL
    first_name: str
    last_name: str
    profile_picture: str = ""
    joined_channels: List[str] = []
    created_at: int = generate_timestamp()
