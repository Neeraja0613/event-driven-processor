import json
import os
import pika
from db import process_event

import time

connection = None

while connection is None:
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=os.getenv("RABBITMQ_HOST")
            )
        )
        print("Connected to RabbitMQ")

    except Exception:
        print("RabbitMQ not ready. Retrying in 5 seconds...")
        time.sleep(5)

channel = connection.channel()

channel.exchange_declare(
    exchange="dlx_exchange",
    exchange_type="direct",
    durable=True
)

channel.queue_declare(
    queue="user_activity_dlq",
    durable=True
)

channel.queue_bind(
    exchange="dlx_exchange",
    queue="user_activity_dlq",
    routing_key="dlq"
)

channel.queue_declare(
    queue="user_activity_queue",
    durable=True,
    arguments={
        "x-dead-letter-exchange": "dlx_exchange",
        "x-dead-letter-routing-key": "dlq"
    }
)

channel.basic_qos(prefetch_count=1)


def callback(ch, method, properties, body):

    try:

        event = json.loads(body)

        required = [
            "event_id",
            "user_id",
            "event_type",
            "timestamp",
            "payload"
        ]

        for field in required:
            if field not in event:
                raise Exception(f"Missing field {field}")

        process_event(event)

        print("Processed:", event)

        ch.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except Exception as e:

        print("ERROR:", e)

        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )


channel.basic_consume(
    queue="user_activity_queue",
    on_message_callback=callback
)

print("Waiting for messages...")
channel.start_consuming()