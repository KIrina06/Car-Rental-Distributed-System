from django.db import migrations
import uuid


CAR_UIDS = [
    uuid.UUID("109b42f3-198d-4c89-9276-a7520a7120ab"),
    uuid.UUID("f7b7f3d1-45e3-4c25-9875-b189d5d01a01"),
    uuid.UUID("7f3d0a3e-2c81-4db6-9e7b-1b72f5c7a002"),
    uuid.UUID("a1c0f5b2-5c4a-4e5d-9e3a-1234f5c7a003"),
    uuid.UUID("c8e2a7f4-9b61-45a1-83a0-1234f5c7a004"),
    uuid.UUID("d2b5f9c3-1a2e-4c7b-8e6f-1234f5c7a005"),
    uuid.UUID("e9f1b8a6-7c3d-4e2f-9a1b-1234f5c7a006"),
    uuid.UUID("f4a7c2e9-6d1b-4a3c-8e5f-1234f5c7a007"),
]


def create_initial_cars(apps, schema_editor):
    Car = apps.get_model("api", "Car")

    cars = [
        {
            "car_uid": CAR_UIDS[0],
            "brand": "Mercedes Benz",
            "model": "GLA 250",
            "registration_number": "ЛО777Х799",
            "power": 249,
            "type": "SEDAN",
            "price": 3500,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[1],
            "brand": "BMW",
            "model": "X5",
            "registration_number": "А111АА777",
            "power": 340,
            "type": "SUV",
            "price": 6200,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[2],
            "brand": "Audi",
            "model": "A6",
            "registration_number": "В222ВВ777",
            "power": 245,
            "type": "SEDAN",
            "price": 4800,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[3],
            "brand": "Toyota",
            "model": "Camry",
            "registration_number": "С333СС777",
            "power": 181,
            "type": "SEDAN",
            "price": 3200,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[4],
            "brand": "Volkswagen",
            "model": "Tiguan",
            "registration_number": "Е444ЕЕ777",
            "power": 180,
            "type": "SUV",
            "price": 4100,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[5],
            "brand": "Kia",
            "model": "Rio",
            "registration_number": "К555КК777",
            "power": 123,
            "type": "SEDAN",
            "price": 2100,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[6],
            "brand": "Hyundai",
            "model": "Creta",
            "registration_number": "Н666НН777",
            "power": 149,
            "type": "SUV",
            "price": 3000,
            "availability": True,
        },
        {
            "car_uid": CAR_UIDS[7],
            "brand": "Tesla",
            "model": "Model 3",
            "registration_number": "Т777ТТ777",
            "power": 283,
            "type": "ELECTRIC",
            "price": 7000,
            "availability": True,
        },
    ]

    for car in cars:
        Car.objects.get_or_create(
            car_uid=car["car_uid"],
            defaults=car,
        )


def delete_initial_cars(apps, schema_editor):
    Car = apps.get_model("api", "Car")
    Car.objects.filter(car_uid__in=CAR_UIDS).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("api", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_initial_cars, delete_initial_cars),
    ]