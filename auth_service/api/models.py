from django.db import models
import uuid
from django.utils import timezone

class User(models.Model):
    ROLE_CHOICES = (
        ('USER', 'USER'),
        ('ADMIN', 'ADMIN'),
    )

    username = models.CharField(max_length=80, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    first_name = models.CharField(max_length=80, blank=True)
    last_name = models.CharField(max_length=80, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='USER')

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.username

class AuthorizationCode(models.Model):
    code = models.UUIDField(default=uuid.uuid4, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    client_id = models.CharField(max_length=100)
    redirect_uri = models.CharField(max_length=255)
    scope = models.CharField(max_length=255)
    expires_at = models.DateTimeField()
    used = models.BooleanField(default=False)

    class Meta:
        db_table = 'authorization_codes'

    def is_valid(self):
        return not self.used and self.expires_at > timezone.now()