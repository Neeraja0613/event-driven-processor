import pika
import json

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)

channel = connection.channel()

event = {
    "bad_data": True
}

channel.basic_publish(
    exchange="",
    routing_key="user_activity_queue",
    body=json.dumps(event)
)

print("Bad message sent")

connection.close()