import os
import sys
from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api"

    def ready(self):
        if os.environ.get("RUN_MAIN") == "true" or "runserver" not in sys.argv:
            from .kafka_consumer import start_consumer_thread
            start_consumer_thread()
