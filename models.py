from pydantic import BaseModel
from typing import List
from enum import Enum


class ModeEnum(int, Enum):
    pincode = 1
    building = 2
    both = 3


class Location(BaseModel):
    location: str  # Example: "12.9259,77.5832"


class LocationsRequest(BaseModel):
    locations: List[Location]
    mode: ModeEnum = ModeEnum.both

