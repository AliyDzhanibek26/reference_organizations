from app.database import SessionLocal
from app.models.models import Activity, Building, Organization, PhoneNumber


def seed_database() -> None:
    db = SessionLocal()
    try:
        if db.query(Building).count() > 0:
            print("Database already seeded, skipping.")
            return

        b1 = Building(address="г. Москва, ул. Ленина 1, офис 3", latitude=55.7558, longitude=37.6173)
        b2 = Building(address="г. Новосибирск, ул. Блюхера 32/1", latitude=54.9884, longitude=82.9131)
        b3 = Building(address="г. Москва, ул. Тверская 10", latitude=55.7640, longitude=37.6062)
        b4 = Building(address="г. Санкт-Петербург, Невский пр. 5", latitude=59.9311, longitude=30.3609)
        db.add_all([b1, b2, b3, b4])
        db.flush()

        food = Activity(name="Еда", level=1)
        cars = Activity(name="Автомобили", level=1)
        db.add_all([food, cars])
        db.flush()

        meat = Activity(name="Мясная продукция", parent_id=food.id, level=2)
        dairy = Activity(name="Молочная продукция", parent_id=food.id, level=2)
        trucks = Activity(name="Грузовые", parent_id=cars.id, level=2)
        passenger = Activity(name="Легковые", parent_id=cars.id, level=2)
        db.add_all([meat, dairy, trucks, passenger])
        db.flush()

        parts = Activity(name="Запчасти", parent_id=passenger.id, level=3)
        accessories = Activity(name="Аксессуары", parent_id=passenger.id, level=3)
        db.add_all([parts, accessories])
        db.flush()

        org1 = Organization(name='ООО "Рога и Копыта"', building_id=b1.id)
        org2 = Organization(name='ИП "Молоко и Мёд"', building_id=b1.id)
        org3 = Organization(name='ЗАО "АвтоМир"', building_id=b2.id)
        org4 = Organization(name='ООО "Фермерский Дом"', building_id=b3.id)
        org5 = Organization(name='ООО "ТрансАвто"', building_id=b2.id)
        org6 = Organization(name='ИП "Автозапчасти Север"', building_id=b4.id)
        db.add_all([org1, org2, org3, org4, org5, org6])
        db.flush()

        db.add_all([
            PhoneNumber(organization_id=org1.id, phone="2-222-222"),
            PhoneNumber(organization_id=org1.id, phone="3-333-333"),
            PhoneNumber(organization_id=org1.id, phone="8-923-666-13-13"),
            PhoneNumber(organization_id=org2.id, phone="8-800-555-35-35"),
            PhoneNumber(organization_id=org3.id, phone="8-913-123-45-67"),
            PhoneNumber(organization_id=org3.id, phone="8-913-123-45-68"),
            PhoneNumber(organization_id=org4.id, phone="8-916-000-11-22"),
            PhoneNumber(organization_id=org5.id, phone="8-913-999-88-77"),
            PhoneNumber(organization_id=org6.id, phone="8-812-100-20-30"),
        ])

        org1.activities = [meat]
        org2.activities = [dairy]
        org3.activities = [passenger, accessories]
        org4.activities = [food, meat, dairy]
        org5.activities = [trucks]
        org6.activities = [parts, accessories]

        db.commit()
        print("Database seeded successfully.")
    except Exception as exc:
        db.rollback()
        print(f"Seeding failed: {exc}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
