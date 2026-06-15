import json
import os
import threading
import time

from kafka import KafkaConsumer
from kafka.errors import KafkaError, NoBrokersAvailable
from django.db import close_old_connections

from .models import ActionEvent


KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:29092")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "rental-events")


def handle_event(event):
    ActionEvent.objects.create(
        event_type=event.get("eventType", ""),
        username=event.get("username", ""),
        role=event.get("role", "USER"),
        rental_uid=event.get("rentalUid", ""),
        car_uid=event.get("carUid", ""),
        payment_uid=event.get("paymentUid", ""),
        price=event.get("price"),
    )


def consume_events():
    while True:
        consumer = None

        try:
            consumer = KafkaConsumer(
                KAFKA_TOPIC,
                bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                value_deserializer=lambda value: json.loads(value.decode("utf-8")),
                auto_offset_reset="earliest",
                enable_auto_commit=True,
                group_id="statistics-service",
                api_version_auto_timeout_ms=30000,
                request_timeout_ms=30000,
            )

            for message in consumer:
                close_old_connections()
                handle_event(message.value)

        except (NoBrokersAvailable, KafkaError, Exception) as e:
            print("Kafka consumer error:", str(e))
            time.sleep(5)
        finally:
            if consumer is not None:
                consumer.close()


def start_consumer_thread():
    thread = threading.Thread(target=consume_events, daemon=True)
    thread.start()
