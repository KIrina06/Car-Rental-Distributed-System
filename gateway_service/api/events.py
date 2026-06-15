import json
import os
from datetime import datetime

from kafka import KafkaProducer


KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:29092")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "rental-events")

_producer = None


def get_producer():
    global _producer

    if _producer is None:
        _producer = KafkaProducer(
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda value: json.dumps(value).encode("utf-8"),
        )

    return _producer


def send_event(event_type, payload):
    try:
        event = {
            "eventType": event_type,
            "createdAt": datetime.utcnow().isoformat(),
            **payload,
        }

        producer = get_producer()
        producer.send(KAFKA_TOPIC, event)
        producer.flush()
    except Exception as e:
        print("Kafka send error:", str(e))