from pydantic import BaseModel

from app.schemas.activity import ActivitySimple
from app.schemas.building import BuildingResponse


class PhoneNumberResponse(BaseModel):
    phone: str

    model_config = {"from_attributes": True}


class OrganizationResponse(BaseModel):
    id: int
    name: str
    building: BuildingResponse
    phone_numbers: list[PhoneNumberResponse]
    activities: list[ActivitySimple]

    model_config = {"from_attributes": True}
