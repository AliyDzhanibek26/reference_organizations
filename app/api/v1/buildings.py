from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud
from app.api.deps import require_api_key
from app.database import get_db
from app.schemas.building import BuildingResponse

router = APIRouter(prefix="/buildings", tags=["Здания"])


@router.get(
    "/",
    response_model=list[BuildingResponse],
    summary="Список всех зданий",
    description="Возвращает полный список зданий с адресом и координатами.",
)
def list_buildings(
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    return crud.building.get_buildings(db)
