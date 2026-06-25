import pika
import json
import uuid
from datetime import datetime

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)

channel = connection.channel()

users = [
    str(uuid.uuid4()),
    str(uuid.uuid4()),
    str(uuid.uuid4())
]

event_types = [
    "view",
    "click",
    "purchase",
    "view",
    "click"
]

for user in users:

    for event_type in event_types:

        event = {
            "event_id": str(uuid.uuid4()),
            "user_id": user,
            "event_type": event_type,
            "timestamp": datetime.utcnow().isoformat(),
            "payload": {
                "page": "/home"
            }
        }

        channel.basic_publish(
            exchange="",
            routing_key="user_activity_queue",
            body=json.dumps(event),
            properties=pika.BasicProperties(
                delivery_mode=2
            )
        )

        print("Sent:", event)

connection.close()