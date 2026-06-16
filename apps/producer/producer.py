import os
import pika
import json

rabbitmq_host = os.getenv(
    "RABBITMQ_HOST",
    "rabbitmq"
)

queue_name = os.getenv(
    "QUEUE_NAME",
    "orders"
)

connection = pika.BlockingConnection(
    pika.ConnectionParameters(rabbitmq_host)
)

channel = connection.channel()

channel.queue_declare(
    queue=queue_name,
    durable=True
)

message = {
    "order_id": 1,
    "amount": 10000
}

channel.basic_publish(
    exchange="",
    routing_key=queue_name,
    body=json.dumps(message)
)

print(f"Sent: {message}")

connection.close()