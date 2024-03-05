from pydantic import BaseModel


class Location(BaseModel):
    city: str = "Turku"
    zip_code: str = "20540"
    country: str = "Finland"
    latitude: float
    longitude: float
