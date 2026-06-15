from django.db import migrations
from django.contrib.auth.hashers import make_password


def create_initial_users(apps, schema_editor):
    User = apps.get_model("api", "User")

    User.objects.get_or_create(
        username="admin",
        defaults={
            "email": "admin@mail.ru",
            "password": make_password("admin123"),
            "first_name": "Admin",
            "last_name": "User",
            "role": "ADMIN",
        }
    )

    User.objects.get_or_create(
        username="user",
        defaults={
            "email": "user@mail.ru",
            "password": make_password("user123"),
            "first_name": "Regular",
            "last_name": "User",
            "role": "USER",
        }
    )


def delete_initial_users(apps, schema_editor):
    User = apps.get_model("api", "User")
    User.objects.filter(username__in=["admin", "user"]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("api", "0002_authorizationcode"),
    ]

    operations = [
        migrations.RunPython(create_initial_users, delete_initial_users),
    ]