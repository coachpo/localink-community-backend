from pydantic import BaseModel


class Location(BaseModel):
    city: str
    zip_code: str
    country: str
    latitude: float
    longitude: float
