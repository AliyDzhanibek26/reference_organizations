from pydantic import BaseModel, Field


class BuildingResponse(BaseModel):
    id: int
    address: str
    latitude: float = Field(..., description="Широта")
    longitude: float = Field(..., description="Долгота")

    model_config = {"from_attributes": True}
