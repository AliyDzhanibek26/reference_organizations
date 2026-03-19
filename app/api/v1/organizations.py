from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app import crud
from app.api.deps import require_api_key
from app.database import get_db
from app.schemas.organization import OrganizationResponse

router = APIRouter(prefix="/organizations", tags=["Организации"])


@router.get("/in-building/{building_id}", response_model=list[OrganizationResponse])
def organizations_in_building(
    building_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    return crud.organization.get_organizations_by_building(db, building_id)


@router.get("/by-activity/{activity_id}", response_model=list[OrganizationResponse])
def organizations_by_activity(
    activity_id: int,
    recursive: bool = Query(default=True),
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    return crud.organization.get_organizations_by_activity(
        db, activity_id, recursive=recursive
    )


@router.get("/geo/radius", response_model=list[OrganizationResponse])
def organizations_by_radius(
    lat: float = Query(...),
    lon: float = Query(...),
    radius_km: float = Query(..., gt=0),
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    return crud.organization.get_by_radius(db, lat, lon, radius_km)


@router.get("/geo/rectangle", response_model=list[OrganizationResponse])
def organizations_by_rectangle(
    lat_min: float = Query(...),
    lat_max: float = Query(...),
    lon_min: float = Query(...),
    lon_max: float = Query(...),
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    if lat_min >= lat_max or lon_min >= lon_max:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="lat_min must be < lat_max and lon_min must be < lon_max",
        )
    return crud.organization.get_by_rectangle(db, lat_min, lat_max, lon_min, lon_max)


@router.get("/search", response_model=list[OrganizationResponse])
def search_organizations(
    name: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    return crud.organization.search_by_name(db, name)


@router.get("/{org_id}", response_model=OrganizationResponse)
def get_organization(
    org_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_api_key),
):
    org = crud.organization.get_organization(db, org_id)
    if org is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Organization with id={org_id} not found",
        )
    return org
