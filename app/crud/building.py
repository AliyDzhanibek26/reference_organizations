from sqlalchemy.orm import Session

from app.models.models import Building


def get_buildings(db: Session) -> list[Building]:
    return db.query(Building).order_by(Building.id).all()


def get_building(db: Session, building_id: int) -> Building | None:
    return db.query(Building).filter(Building.id == building_id).first()
