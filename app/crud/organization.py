import math

from sqlalchemy.orm import Session, joinedload, selectinload

from app.models.models import Activity, Building, Organization


def _haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def _activity_subtree_ids(db: Session, activity_id: int) -> list[int]:
    root = (
        db.query(Activity)
        .options(
            joinedload(Activity.children).joinedload(Activity.children)
        )
        .filter(Activity.id == activity_id)
        .first()
    )
    if root is None:
        return []

    ids: list[int] = [root.id]
    for child in root.children:
        ids.append(child.id)
        for grandchild in child.children:
            ids.append(grandchild.id)
    return ids


def _eager_query(db: Session):
    return db.query(Organization).options(
        joinedload(Organization.building),
        selectinload(Organization.phone_numbers),
        selectinload(Organization.activities),
    )


def get_organization(db: Session, org_id: int) -> Organization | None:
    return _eager_query(db).filter(Organization.id == org_id).first()


def get_organizations_by_building(db: Session, building_id: int) -> list[Organization]:
    return (
        _eager_query(db)
        .filter(Organization.building_id == building_id)
        .all()
    )


def get_organizations_by_activity(
    db: Session, activity_id: int, *, recursive: bool = True
) -> list[Organization]:
    if recursive:
        ids = _activity_subtree_ids(db, activity_id)
    else:
        ids = [activity_id]

    if not ids:
        return []

    return (
        _eager_query(db)
        .join(Organization.activities)
        .filter(Activity.id.in_(ids))
        .distinct()
        .all()
    )


def search_by_name(db: Session, name: str) -> list[Organization]:
    return (
        _eager_query(db)
        .filter(Organization.name.ilike(f"%{name}%"))
        .all()
    )


def get_by_radius(
    db: Session, lat: float, lon: float, radius_km: float
) -> list[Organization]:
    lat_delta = radius_km / 111.0
    lon_delta = radius_km / (111.0 * max(math.cos(math.radians(lat)), 1e-6))

    candidate_buildings = (
        db.query(Building)
        .filter(
            Building.latitude.between(lat - lat_delta, lat + lat_delta),
            Building.longitude.between(lon - lon_delta, lon + lon_delta),
        )
        .all()
    )

    building_ids = [
        b.id
        for b in candidate_buildings
        if _haversine_km(lat, lon, b.latitude, b.longitude) <= radius_km
    ]

    if not building_ids:
        return []

    return (
        _eager_query(db)
        .filter(Organization.building_id.in_(building_ids))
        .all()
    )


def get_by_rectangle(
    db: Session,
    lat_min: float,
    lat_max: float,
    lon_min: float,
    lon_max: float,
) -> list[Organization]:
    building_ids = [
        b.id
        for b in db.query(Building)
        .filter(
            Building.latitude.between(lat_min, lat_max),
            Building.longitude.between(lon_min, lon_max),
        )
        .all()
    ]

    if not building_ids:
        return []

    return (
        _eager_query(db)
        .filter(Organization.building_id.in_(building_ids))
        .all()
    )
